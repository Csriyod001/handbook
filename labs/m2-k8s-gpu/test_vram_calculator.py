"""
Pytest Unit Tests for Module 2 GPU VRAM Sizing Calculator (`vram_calculator.py`)
================================================================================
Verifies pure binary GiB (1024^3 bytes) sizing on ECC-usable NVIDIA L4 (22.50 GiB usable / 24.00 GiB raw):
1. Exact GQA KV-Cache per token for `meta-llama/Llama-3.1-8B-Instruct` (128 KiB = 131,072 bytes)
   and `Qwen/Qwen2.5-7B-Instruct` (56 KiB = 57,344 bytes).
2. Worked Example 1: Llama-3.1-8B (FP16, S=8192, C=32) requires 49.46 GiB (32.00 GiB exact KV) and exceeds L4.
3. Worked Example 2: Qwen2.5-7B-Instruct-AWQ real untied weights (~5.22 GiB / 5.61 GB) fits ECC-usable L4
   with 4.41x KV-Cache pool expansion (58,700 -> 258,773 tokens under vLLM V1 profile_run overhead).
4. Time-Slicing 4 replicas at gpu_memory_utilization=0.80 (4 x 0.20) with `--enforce-eager` saves >= 5.5 GiB
   of CUDA Graph VRAM overhead and yields exact capacity `Max C=122/rep, 488 total`.
5. Tied `Qwen2.5-3B-Instruct-AWQ` (~1.94 GiB) fits RTX 4050 6.00 GiB with FP8 KV-Cache.
"""

from __future__ import annotations

from vram_calculator import (
    GIB,
    L4_ECC_USABLE_GIB,
    L4_RAW_GIB,
    MODEL_CATALOG,
    RTX4050_RAW_GIB,
    calculate_vram_sizing,
    compute_kv_cache_bytes_per_token,
)


def test_llama3_8b_fp16_kv_cache_per_token() -> None:
    """Llama-3.1-8B (L=32, H_kv=8, d_head=128, FP16=2B) must equal 131,072 bytes (128 KiB) per token."""
    llama8b = MODEL_CATALOG["meta-llama/Llama-3.1-8B-Instruct"]
    kv_bytes = compute_kv_cache_bytes_per_token(llama8b, kv_precision="fp16")
    assert kv_bytes == 131072, f"Expected 131072 bytes (128 KiB), got {kv_bytes}"
    assert kv_bytes // 1024 == 128


def test_qwen25_7b_fp16_kv_cache_per_token_pure_binary() -> None:
    """Qwen2.5-7B (L=28, H_kv=4, d_head=128, BF16/FP16=2B) must equal 57,344 bytes (56 KiB) per token."""
    qwen7b = MODEL_CATALOG["Qwen/Qwen2.5-7B-Instruct"]
    kv_bytes = compute_kv_cache_bytes_per_token(qwen7b, kv_precision="fp16")
    assert kv_bytes == 57344, f"Expected 57344 bytes (56 KiB), got {kv_bytes}"
    assert kv_bytes // 1024 == 56
    assert GIB == 1024**3
    assert L4_RAW_GIB == 24.00
    assert L4_ECC_USABLE_GIB == 22.50


def test_llama3_8b_fp16_exceeds_l4_22_5gib() -> None:
    """Llama-3.1-8B FP16 at S=8192, C=32 requires 49.46 GiB (exact 32.00 GiB KV) and OOMs on L4."""
    llama8b = MODEL_CATALOG["meta-llama/Llama-3.1-8B-Instruct"]
    res = calculate_vram_sizing(
        llama8b,
        weight_precision="fp16",
        kv_precision="fp16",
        seq_len=8192,
        concurrent_seqs=32,
        gpu_vram_gib=L4_ECC_USABLE_GIB,
        gpu_memory_utilization=0.92,
    )
    assert res.weights_gib == 14.96
    assert res.kv_cache_gib == 32.00
    assert res.overhead_gib == 2.50
    assert res.total_vram_gib == 49.46
    assert res.fits_gpu is False


def test_qwen25_7b_awq_real_untied_weights_and_4_41x_kv_expansion() -> None:
    """
    Qwen2.5-7B-Instruct-AWQ (real untied FP16 embed_tokens + lm_head ~5.22 GiB) at U=0.92
    must fit ECC-usable L4 (22.50 GiB) and expand KV-Cache pool by 4.41x vs BF16 (U=0.85).
    """
    qwen7b = MODEL_CATALOG["Qwen/Qwen2.5-7B-Instruct"]

    # Conservative pre-deploy sizing (default 2.50 GiB overhead)
    baseline_bf16 = calculate_vram_sizing(
        qwen7b,
        weight_precision="bf16",
        kv_precision="fp16",
        seq_len=4096,
        concurrent_seqs=32,
        gpu_vram_gib=L4_ECC_USABLE_GIB,
        gpu_memory_utilization=0.85,
    )
    optimized_awq = calculate_vram_sizing(
        qwen7b,
        weight_precision="int4_awq",
        kv_precision="fp16",
        seq_len=4096,
        concurrent_seqs=32,
        gpu_vram_gib=L4_ECC_USABLE_GIB,
        gpu_memory_utilization=0.92,
    )

    assert baseline_bf16.fits_gpu is False
    assert baseline_bf16.weights_gib == 14.19
    assert optimized_awq.fits_gpu is True
    assert 5.0 <= optimized_awq.weights_gib <= 5.5
    assert optimized_awq.weights_gib == 5.22
    assert (
        optimized_awq.max_concurrent_seqs_on_gpu
        >= baseline_bf16.max_concurrent_seqs_on_gpu * 4
    )

    # Exact vLLM V1 profile_run KV-Cache pool expansion (Ch3 SSOT: 1.80 GiB BF16 vs 1.66 GiB AWQ)
    profile_bf16 = calculate_vram_sizing(
        qwen7b,
        weight_precision="bf16",
        kv_precision="fp16",
        seq_len=4096,
        concurrent_seqs=32,
        gpu_vram_gib=L4_ECC_USABLE_GIB,
        gpu_memory_utilization=0.85,
        runtime_overhead_gib=1.80,
    )
    profile_awq = calculate_vram_sizing(
        qwen7b,
        weight_precision="int4_awq",
        kv_precision="fp16",
        seq_len=4096,
        concurrent_seqs=32,
        gpu_vram_gib=L4_ECC_USABLE_GIB,
        gpu_memory_utilization=0.92,
        runtime_overhead_gib=1.66,
    )
    assert abs(profile_bf16.available_kv_pool_gib - 3.135) < 0.01
    assert abs(profile_awq.available_kv_pool_gib - 13.82) < 0.01
    assert 58600 <= profile_bf16.max_kv_tokens_on_gpu <= 58800
    assert 258500 <= profile_awq.max_kv_tokens_on_gpu <= 259000
    expansion = profile_awq.available_kv_pool_gib / profile_bf16.available_kv_pool_gib
    assert 4.38 <= expansion <= 4.44


def test_time_slicing_enforce_eager_savings_and_0_80_utilization() -> None:
    """
    Running 4 time-sliced replicas of Qwen2.5-0.5B at gpu_memory_utilization=0.80 (4 x 0.20)
    with --enforce-eager must save >= 5.5 GiB vs 2.20 GiB/rep CUDA Graphs and yield Max C=122/rep, 488 total.
    """
    qwen05b = MODEL_CATALOG["Qwen/Qwen2.5-0.5B-Instruct"]
    with_cuda_graphs = calculate_vram_sizing(
        qwen05b,
        weight_precision="bf16",
        seq_len=2048,
        concurrent_seqs=8,
        gpu_vram_gib=L4_ECC_USABLE_GIB,
        gpu_memory_utilization=0.80,
        num_replicas=4,
        enforce_eager=False,
    )
    with_enforce_eager = calculate_vram_sizing(
        qwen05b,
        weight_precision="bf16",
        seq_len=2048,
        concurrent_seqs=8,
        gpu_vram_gib=L4_ECC_USABLE_GIB,
        gpu_memory_utilization=0.80,
        num_replicas=4,
        enforce_eager=True,
    )
    assert with_cuda_graphs.overhead_gib == 8.80  # 4 * 2.20 GiB conservative multi-replica CUDA Graph
    assert with_enforce_eager.overhead_gib == 2.80  # 4 * 0.70 GiB eager mode
    vram_saved = with_cuda_graphs.total_vram_gib - with_enforce_eager.total_vram_gib
    assert vram_saved >= 5.5
    assert with_enforce_eager.fits_gpu is True
    assert with_enforce_eager.max_concurrent_per_replica == 122
    assert with_enforce_eager.max_concurrent_seqs_on_gpu == 488


def test_max_concurrent_sequences_solver() -> None:
    """Max concurrent sequences solver must return 0 when weights alone exceed usable VRAM."""
    llama8b = MODEL_CATALOG["meta-llama/Llama-3.1-8B-Instruct"]
    res = calculate_vram_sizing(
        llama8b,
        weight_precision="fp32",  # 29.91 GiB weights > 22.50 GiB L4
        seq_len=2048,
        concurrent_seqs=1,
        gpu_vram_gib=L4_ECC_USABLE_GIB,
    )
    assert res.fits_gpu is False
    assert res.max_concurrent_seqs_on_gpu == 0


def test_qwen25_3b_awq_fits_rtx4050_6gib() -> None:
    """Tied Qwen2.5-3B-AWQ (~1.94 GiB) with FP8 KV-Cache and --enforce-eager must fit 6 GiB RTX 4050."""
    qwen3b = MODEL_CATALOG["Qwen/Qwen2.5-3B-Instruct"]
    res = calculate_vram_sizing(
        qwen3b,
        weight_precision="int4_awq",
        kv_precision="fp8",
        seq_len=2048,
        concurrent_seqs=8,
        gpu_vram_gib=RTX4050_RAW_GIB,
        gpu_memory_utilization=0.85,
        enforce_eager=True,
    )
    assert res.fits_gpu is True
    assert 1.85 <= res.weights_gib <= 2.00
    assert res.max_concurrent_seqs_on_gpu >= 30


def test_qwen25_7b_fp8_doubles_kv_capacity_per_token() -> None:
    """FP8 KV-Cache halves bytes/token vs FP16 (28 KiB vs 56 KiB) and fits ECC-usable L4 with real FP8 weights."""
    qwen7b = MODEL_CATALOG["Qwen/Qwen2.5-7B-Instruct"]
    fp16_kv = compute_kv_cache_bytes_per_token(qwen7b, kv_precision="fp16")
    fp8_kv = compute_kv_cache_bytes_per_token(qwen7b, kv_precision="fp8")
    assert fp8_kv * 2 == fp16_kv
    assert fp8_kv == 28672
    res = calculate_vram_sizing(
        qwen7b,
        weight_precision="fp8",
        kv_precision="fp8",
        seq_len=4096,
        concurrent_seqs=32,
        gpu_vram_gib=L4_ECC_USABLE_GIB,
        gpu_memory_utilization=0.92,
    )
    assert res.fits_gpu is True
    assert 7.9 <= res.weights_gib <= 8.3
    assert res.max_concurrent_seqs_on_gpu >= 90
