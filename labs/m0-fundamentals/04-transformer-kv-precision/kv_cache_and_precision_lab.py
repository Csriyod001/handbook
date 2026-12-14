"""Zero-GPU Python lab simulating KV-Cache FLOPs, Thai Token Fertility, FP16 vs BF16, and RTN vs AWQ."""

from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class KvCacheComparison:
    """Comparison of autoregressive decoding FLOPs with and without KV-Cache."""

    prompt_len: int
    gen_tokens: int
    no_cache_attention_ops: int
    with_cache_attention_ops: int
    speedup_ratio: float


def compare_kv_cache_flops(
    seq_len: int = 2048,
    gen_tokens: int = 256,
    hidden_dim: int = 3584,
    num_layers: int = 28,
) -> KvCacheComparison:
    """Compare attention Q*K^T + P*V MACs without vs with KV-Cache during decode."""
    no_cache_ops = 0
    with_cache_ops = 0

    for step in range(gen_tokens):
        cur_len = seq_len + step + 1
        # Without KV-Cache: recompute Q, K, V attention over all cur_len tokens -> O(cur_len^2)
        no_cache_ops += num_layers * 2 * (cur_len * cur_len * hidden_dim)
        # With KV-Cache: only 1 new query token attends to cur_len cached K/V tokens -> O(cur_len)
        with_cache_ops += num_layers * 2 * (1 * cur_len * hidden_dim)

    return KvCacheComparison(
        prompt_len=seq_len,
        gen_tokens=gen_tokens,
        no_cache_attention_ops=no_cache_ops,
        with_cache_attention_ops=with_cache_ops,
        speedup_ratio=no_cache_ops / max(1, with_cache_ops),
    )


@dataclass(frozen=True)
class TokenFertilityResult:
    """Estimated token counts and KV-Cache impact for English vs Thai text."""

    english_tokens: int
    thai_tokens: int
    fertility_multiplier: float


def estimate_thai_token_fertility(
    english_chars: int = 1000,
    thai_chars: int = 1000,
) -> TokenFertilityResult:
    """Estimate BPE token counts for equivalent character lengths in English vs Thai."""
    # Typical BPE: English ~4.0 chars/token, Thai ~1.5 chars/token (approx 2.67x inflation)
    en_tokens = math.ceil(english_chars / 4.0)
    th_tokens = math.ceil(thai_chars / 1.5)
    return TokenFertilityResult(
        english_tokens=en_tokens,
        thai_tokens=th_tokens,
        fertility_multiplier=th_tokens / max(1, en_tokens),
    )


@dataclass(frozen=True)
class PrecisionOverflowResult:
    """Comparison of IEEE FP16 vs Google Brain BF16 range on a scalar value."""

    input_value: float
    fp16_value: float
    fp16_overflowed: bool
    bf16_value: float
    bf16_overflowed: bool


def simulate_fp16_vs_bf16_overflow(value: float = 80_000.0) -> PrecisionOverflowResult:
    """Demonstrate FP16 max normal (65504.0) overflow vs BF16 (8-bit exponent, max ~3.39e38)."""
    fp16_max = 65504.0
    bf16_max = 3.3895313892515355e38

    fp16_over = abs(value) > fp16_max
    bf16_over = abs(value) > bf16_max
    fp16_val = math.copysign(math.inf, value) if fp16_over else round(value, 1)
    # BF16 keeps 7 mantissa bits (~2-3 decimal digits precision)
    bf16_val = math.copysign(math.inf, value) if bf16_over else float(f"{value:.3g}")

    return PrecisionOverflowResult(
        input_value=value,
        fp16_value=fp16_val,
        fp16_overflowed=fp16_over,
        bf16_value=bf16_val,
        bf16_overflowed=bf16_over,
    )


@dataclass(frozen=True)
class QuantizationComparison:
    """MSE comparison between Naive RTN INT4 and Activation-Aware (AWQ-style) INT4."""

    rtn_output_mse: float
    awq_output_mse: float
    error_reduction_factor: float


def _quantize_dequantize_int4(values: list[float]) -> list[float]:
    """Symmetric signed 4-bit [-7, 7] round-to-nearest quantization."""
    max_abs = max(abs(v) for v in values)
    if max_abs == 0.0:
        return [0.0 for _ in values]
    scale = max_abs / 7.0
    return [max(-7, min(7, round(v / scale))) * scale for v in values]


def compare_int4_rtn_vs_awq(
    weights: list[float] | None = None,
    activations: list[float] | None = None,
) -> QuantizationComparison:
    """Compare output dot-product error on a salient activation channel (AWQ intuition)."""
    if weights is None:
        # 8 weight channels; channel 0 has small weight but huge activation outlier
        weights = [0.25, -0.80, 0.45, -0.30, 0.90, -0.55, 0.20, -0.40]
    if activations is None:
        # Channel 0 is a salient activation outlier (12.0 vs ~0.5)
        activations = [12.0, 0.4, -0.5, 0.3, -0.6, 0.5, -0.2, 0.4]

    fp_ref = sum(w * x for w, x in zip(weights, activations))

    # 1. Naive RTN INT4: treats all channels equally; small salient weight suffers coarse rounding
    w_rtn = _quantize_dequantize_int4(weights)
    rtn_out = sum(w * x for w, x in zip(w_rtn, activations))
    rtn_mse = (fp_ref - rtn_out) ** 2

    # 2. AWQ-style Activation-Aware Scaling: scale up salient channel 0 by s=4.0 before quantizing,
    #    then divide activation by s=4.0 at runtime (protecting salient weight from rounding loss)
    scales = [4.0 if abs(x) >= 5.0 else 1.0 for x in activations]
    w_scaled = [w * s for w, s in zip(weights, scales)]
    w_awq_scaled = _quantize_dequantize_int4(w_scaled)
    w_awq = [wq / s for wq, s in zip(w_awq_scaled, scales)]
    awq_out = sum(w * x for w, x in zip(w_awq, activations))
    awq_mse = (fp_ref - awq_out) ** 2

    return QuantizationComparison(
        rtn_output_mse=rtn_mse,
        awq_output_mse=awq_mse,
        error_reduction_factor=rtn_mse / max(1e-12, awq_mse),
    )


def main() -> None:
    kv = compare_kv_cache_flops()
    print("=== 1. Self-Attention KV-Cache Decode FLOPs (Prompt=2048, Gen=256) ===")
    print(f"  Without KV-Cache (O(S^2)): {kv.no_cache_attention_ops:,.0f} ops")
    print(f"  With KV-Cache    (O(S))  : {kv.with_cache_attention_ops:,.0f} ops")
    print(f"  Decode Attention Speedup : {kv.speedup_ratio:,.1f}x\n")

    fert = estimate_thai_token_fertility()
    print("=== 2. Thai vs English Token Fertility (1,000 chars each) ===")
    print(f"  English (~4.0 chars/tok) : {fert.english_tokens} tokens")
    print(f"  Thai    (~1.5 chars/tok) : {fert.thai_tokens} tokens ({fert.fertility_multiplier:.2f}x inflation)\n")

    ovf = simulate_fp16_vs_bf16_overflow(80_000.0)
    print("=== 3. Precision Dynamic Range (Value = 80,000.0) ===")
    print(f"  FP16 (5-bit exp, max 65,504) : {ovf.fp16_value} (overflow={ovf.fp16_overflowed})")
    print(f"  BF16 (8-bit exp, max 3.4e38) : {ovf.bf16_value} (overflow={ovf.bf16_overflowed})\n")

    q = compare_int4_rtn_vs_awq()
    print("=== 4. INT4 Naive RTN vs AWQ Activation-Aware Scaling ===")
    print(f"  Naive RTN Output MSE : {q.rtn_output_mse:.6f}")
    print(f"  AWQ-style Output MSE : {q.awq_output_mse:.6f}")
    print(f"  Error Reduction      : {q.error_reduction_factor:.1f}x lower MSE")


if __name__ == "__main__":
    main()
