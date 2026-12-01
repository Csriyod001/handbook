#!/usr/bin/env python3
"""
GPU VRAM Sizing & Concurrency Calculator for GQA LLMs (Module 2)
================================================================
Implements the exact pure-binary GiB (1 GiB = 1024^3 bytes) mathematical formulas
from Chapter 2, Chapter 3 & SPEC_AND_STYLE_GUIDE.md:
- Model Weights Memory (accounting for untied/tied FP16 embed_tokens + lm_head in INT4/FP8):
  M_weights = (P_fp16 * 2.0 + (P_total - P_fp16) * B_param) / 1024^3  [GiB]
- Grouped-Query Attention (GQA) KV-Cache Memory:
  M_kv_token = 2 * L * H_kv * d_head * B_kv  [Bytes/token, exact KiB/token]
- Per-Process CUDA Context & CUDA Graph Overhead (with `--enforce-eager` support)
- Maximum Concurrent Sequences Solver on ECC-usable GPU VRAM (NVIDIA L4: 24.00 GiB raw / 22.50 GiB usable)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict

GIB: int = 1024**3
L4_RAW_GIB: float = 24.00
L4_ECC_USABLE_GIB: float = 22.50
RTX4050_RAW_GIB: float = 6.00

PRECISION_BYTES: Dict[str, float] = {
    "fp32": 4.0,
    "fp16": 2.0,
    "bf16": 2.0,
    "fp8": 1.0,
    "int8": 1.0,
    # INT4-AWQ quantized transformer blocks: 0.50 B weight + ~0.025 B group-128 FP16 scale/zero metadata
    # (untied/tied FP16 embed_tokens + lm_head are accounted for separately per model architecture)
    "int4_awq": 0.525,
    "int4_raw": 0.50,
}


@dataclass(frozen=True)
class ModelArchSpec:
    """Architectural specification for a Transformer LLM with GQA."""

    model_id: str
    params_billion: float
    num_layers: int
    num_query_heads: int
    num_kv_heads: int
    head_dim: int
    # Parameters kept in FP16 during INT4-AWQ / FP8 quantization (embed_tokens + untied lm_head)
    unquantized_fp16_params_billion: float = 0.0


@dataclass(frozen=True)
class VRAMBreakdown:
    """Detailed GPU VRAM sizing breakdown in pure binary GiB (1024^3 bytes) + decimal GB reference."""

    model_id: str
    weight_precision: str
    kv_precision: str
    seq_len: int
    concurrent_seqs: int
    num_replicas: int
    enforce_eager: bool
    weights_gib: float
    kv_cache_bytes_per_token: int
    kv_cache_gib: float
    overhead_gib: float
    total_vram_gib: float
    total_vram_gb: float
    available_kv_pool_gib: float
    max_kv_tokens_on_gpu: int
    fits_gpu: bool
    max_concurrent_seqs_on_gpu: int

    @property
    def max_concurrent_per_replica(self) -> int:
        """Maximum concurrent sequences supported per replica under time-slicing."""
        return self.max_concurrent_seqs_on_gpu // max(1, self.num_replicas)


# Canonical Model Specs matching SPEC_AND_STYLE_GUIDE.md & Chapters 2-3
MODEL_CATALOG: Dict[str, ModelArchSpec] = {
    "meta-llama/Llama-3.1-8B-Instruct": ModelArchSpec(
        model_id="meta-llama/Llama-3.1-8B-Instruct",
        params_billion=8.03,
        num_layers=32,
        num_query_heads=32,
        num_kv_heads=8,
        head_dim=128,
        # Untied embed_tokens + lm_head: 2 * 128,256 * 4,096 = 1.051B params in FP16
        unquantized_fp16_params_billion=1.051,
    ),
    "Qwen/Qwen2.5-7B-Instruct": ModelArchSpec(
        model_id="Qwen/Qwen2.5-7B-Instruct",
        params_billion=7.62,
        num_layers=28,
        num_query_heads=28,
        num_kv_heads=4,
        head_dim=128,
        # Untied embed_tokens + lm_head: 2 * 152,064 * 3,584 = 1.090B params in FP16 (~5.61 GB = 5.22 GiB AWQ)
        unquantized_fp16_params_billion=1.090,
    ),
    "Qwen/Qwen2.5-3B-Instruct": ModelArchSpec(
        model_id="Qwen/Qwen2.5-3B-Instruct",
        params_billion=3.09,
        num_layers=36,
        num_query_heads=16,
        num_kv_heads=2,
        head_dim=128,
        # Tied embeddings: 151,936 * 2,048 = 0.311B params in FP16 (~2.08 GB = 1.94 GiB AWQ)
        unquantized_fp16_params_billion=0.311,
    ),
    "Qwen/Qwen2.5-0.5B-Instruct": ModelArchSpec(
        model_id="Qwen/Qwen2.5-0.5B-Instruct",
        params_billion=0.494,
        num_layers=24,
        num_query_heads=14,
        num_kv_heads=2,
        head_dim=64,
        # Tied embeddings: 151,936 * 896 = 0.136B params in FP16
        unquantized_fp16_params_billion=0.136,
    ),
}


def compute_kv_cache_bytes_per_token(
    spec: ModelArchSpec, kv_precision: str = "fp16"
) -> int:
    """
    Calculate KV-Cache footprint per token (in bytes) using the GQA formula:
    M_kv_token = 2 * L * H_kv * d_head * B_kv
    """
    if kv_precision not in PRECISION_BYTES:
        raise ValueError(f"Unsupported kv_precision: {kv_precision}")
    b_kv = PRECISION_BYTES[kv_precision]
    return int(2 * spec.num_layers * spec.num_kv_heads * spec.head_dim * b_kv)


def compute_weights_bytes(spec: ModelArchSpec, weight_precision: str = "fp16") -> float:
    """
    Calculate per-replica model weights size in bytes.
    For quantized formats (int4_awq, fp8, int8), unquantized FP16 embed_tokens/lm_head
    parameters remain at 2 bytes/param while transformer blocks use `PRECISION_BYTES`.
    """
    if weight_precision not in PRECISION_BYTES:
        raise ValueError(f"Unsupported weight_precision: {weight_precision}")
    b_param = PRECISION_BYTES[weight_precision]
    if weight_precision in ("int4_awq", "fp8", "int8") and spec.unquantized_fp16_params_billion > 0.0:
        fp16_params = min(spec.params_billion, spec.unquantized_fp16_params_billion)
        quant_params = max(0.0, spec.params_billion - fp16_params)
        return (fp16_params * 1e9 * 2.0) + (quant_params * 1e9 * b_param)
    return spec.params_billion * 1e9 * b_param


def calculate_vram_sizing(
    spec: ModelArchSpec,
    weight_precision: str = "fp16",
    kv_precision: str = "fp16",
    seq_len: int = 4096,
    concurrent_seqs: int = 16,
    gpu_vram_gib: float = L4_ECC_USABLE_GIB,
    gpu_memory_utilization: float = 0.92,
    num_replicas: int = 1,
    enforce_eager: bool = False,
    runtime_overhead_gib: float | None = None,
) -> VRAMBreakdown:
    """
    Compute total VRAM required in pure binary GiB (1024^3 bytes) and solve for
    maximum concurrent sequences supported within `gpu_vram_gib * gpu_memory_utilization`.

    Defaults to NVIDIA L4 ECC-usable VRAM (`22.50 GiB` out of `24.00 GiB` raw hardware)
    and conservative pre-deploy CUDA Graph overhead (`2.50 GiB` single-replica,
    `2.20 GiB` multi-replica, `0.70 GiB` with `--enforce-eager`). Pass
    `runtime_overhead_gib` to model post-`profile_run` vLLM V1 runtime budgets.
    """
    if weight_precision not in PRECISION_BYTES:
        raise ValueError(f"Unsupported weight_precision: {weight_precision}")

    # 1. Model weights memory in pure binary GiB (multiplied by num_replicas for separate processes)
    weights_bytes_per_replica = compute_weights_bytes(spec, weight_precision)
    weights_per_replica_gib = weights_bytes_per_replica / GIB
    weights_gib = weights_per_replica_gib * num_replicas

    # 2. KV-Cache memory in pure binary GiB
    kv_bytes_per_token = compute_kv_cache_bytes_per_token(spec, kv_precision)
    kv_cache_bytes = kv_bytes_per_token * seq_len * concurrent_seqs * num_replicas
    kv_cache_gib = kv_cache_bytes / GIB

    # 3. Runtime Overhead (CUDA Context + Activations + optional CUDA Graphs)
    if runtime_overhead_gib is not None:
        per_replica_overhead_gib = runtime_overhead_gib
    elif enforce_eager:
        per_replica_overhead_gib = 0.70
    elif num_replicas == 1:
        per_replica_overhead_gib = 2.50
    else:
        per_replica_overhead_gib = 2.20
    overhead_gib = per_replica_overhead_gib * num_replicas

    total_vram_gib = weights_gib + kv_cache_gib + overhead_gib
    total_vram_gb = (total_vram_gib * GIB) / 1e9

    usable_vram_gib = gpu_vram_gib * gpu_memory_utilization
    fits_gpu = total_vram_gib <= usable_vram_gib

    # 4. Solve per-replica KV-Cache pool capacity (isolated per process under time-slicing)
    usable_per_replica_gib = usable_vram_gib / max(1, num_replicas)
    available_kv_per_replica_gib = max(
        0.0, usable_per_replica_gib - weights_per_replica_gib - per_replica_overhead_gib
    )
    available_kv_pool_gib = available_kv_per_replica_gib * num_replicas
    bytes_per_sequence = kv_bytes_per_token * seq_len
    max_concurrent_per_rep = int((available_kv_per_replica_gib * GIB) // bytes_per_sequence)
    max_concurrent = max_concurrent_per_rep * num_replicas
    max_kv_tokens = int((available_kv_pool_gib * GIB) // kv_bytes_per_token)

    return VRAMBreakdown(
        model_id=spec.model_id,
        weight_precision=weight_precision,
        kv_precision=kv_precision,
        seq_len=seq_len,
        concurrent_seqs=concurrent_seqs,
        num_replicas=num_replicas,
        enforce_eager=enforce_eager,
        weights_gib=round(weights_gib, 2),
        kv_cache_bytes_per_token=kv_bytes_per_token,
        kv_cache_gib=round(kv_cache_gib, 2),
        overhead_gib=round(overhead_gib, 2),
        total_vram_gib=round(total_vram_gib, 2),
        total_vram_gb=round(total_vram_gb, 2),
        available_kv_pool_gib=round(available_kv_pool_gib, 3),
        max_kv_tokens_on_gpu=max_kv_tokens,
        fits_gpu=fits_gpu,
        max_concurrent_seqs_on_gpu=max_concurrent,
    )


def print_sizing_table() -> None:
    """Print canonical pure-binary GiB VRAM Sizing table for NVIDIA L4 (22.50 GiB ECC-usable / 24.00 GiB raw) & RTX 4050 (6.00 GiB)."""
    llama8b = MODEL_CATALOG["meta-llama/Llama-3.1-8B-Instruct"]
    qwen7b = MODEL_CATALOG["Qwen/Qwen2.5-7B-Instruct"]
    qwen3b = MODEL_CATALOG["Qwen/Qwen2.5-3B-Instruct"]
    qwen05b = MODEL_CATALOG["Qwen/Qwen2.5-0.5B-Instruct"]

    scenarios = [
        (
            "Llama-3.1-8B (FP16, S=8192, C=32)",
            calculate_vram_sizing(
                llama8b,
                weight_precision="fp16",
                kv_precision="fp16",
                seq_len=8192,
                concurrent_seqs=32,
                gpu_vram_gib=L4_ECC_USABLE_GIB,
                gpu_memory_utilization=1.0,
            ),
        ),
        (
            "Qwen2.5-7B (BF16, S=8192, C=16)",
            calculate_vram_sizing(
                qwen7b,
                weight_precision="bf16",
                kv_precision="fp16",
                seq_len=8192,
                concurrent_seqs=16,
                gpu_vram_gib=L4_ECC_USABLE_GIB,
                gpu_memory_utilization=0.85,
            ),
        ),
        (
            "Qwen2.5-7B-AWQ (INT4, S=4096, C=32)",
            calculate_vram_sizing(
                qwen7b,
                weight_precision="int4_awq",
                kv_precision="fp16",
                seq_len=4096,
                concurrent_seqs=32,
                gpu_vram_gib=L4_ECC_USABLE_GIB,
                gpu_memory_utilization=0.92,
            ),
        ),
        (
            "Qwen2.5-7B (FP8 W+KV, S=4096, C=32)",
            calculate_vram_sizing(
                qwen7b,
                weight_precision="fp8",
                kv_precision="fp8",
                seq_len=4096,
                concurrent_seqs=32,
                gpu_vram_gib=L4_ECC_USABLE_GIB,
                gpu_memory_utilization=0.92,
            ),
        ),
        (
            "Qwen2.5-3B-AWQ (RTX4050 6GiB, FP8 KV)",
            calculate_vram_sizing(
                qwen3b,
                weight_precision="int4_awq",
                kv_precision="fp8",
                seq_len=2048,
                concurrent_seqs=8,
                gpu_vram_gib=RTX4050_RAW_GIB,
                gpu_memory_utilization=0.85,
                enforce_eager=True,
            ),
        ),
        (
            "4x Time-Sliced Qwen2.5-0.5B (Eager Mode)",
            calculate_vram_sizing(
                qwen05b,
                weight_precision="bf16",
                kv_precision="fp16",
                seq_len=2048,
                concurrent_seqs=8,
                gpu_vram_gib=L4_ECC_USABLE_GIB,
                gpu_memory_utilization=0.80,
                num_replicas=4,
                enforce_eager=True,
            ),
        ),
    ]

    print("=" * 98)
    print("  GPU VRAM Sizing & Capacity Report (Pure Binary GiB | L4 22.50 GiB ECC-Usable / 24.00 GiB Raw)")
    print("=" * 98)
    print(
        f"{'Scenario':<40} | {'Weights':>8} | {'KV-Cache':>9} | {'Overhead':>8} | {'Total VRAM':>10} | {'Fits GPU?'}"
    )
    print("-" * 98)
    for label, res in scenarios:
        if not res.fits_gpu:
            status = "NO (OOM)"
        elif res.num_replicas > 1:
            status = (
                f"YES (Max C={res.max_concurrent_per_replica}/rep, "
                f"{res.max_concurrent_seqs_on_gpu} total)"
            )
        else:
            status = f"YES (Max C={res.max_concurrent_seqs_on_gpu})"
        print(
            f"{label:<40} | {res.weights_gib:>5.2f}GiB | {res.kv_cache_gib:>6.2f}GiB | "
            f"{res.overhead_gib:>5.2f}GiB | {res.total_vram_gib:>7.2f}GiB | {status}"
        )
    print("=" * 98)


if __name__ == "__main__":
    print_sizing_table()
