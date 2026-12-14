"""Unit tests for the zero-GPU Transformer, KV-Cache, and Precision lab."""

from __future__ import annotations

import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kv_cache_and_precision_lab import (
    compare_int4_rtn_vs_awq,
    compare_kv_cache_flops,
    estimate_thai_token_fertility,
    simulate_fp16_vs_bf16_overflow,
)


class TestTransformerKvPrecisionLab(unittest.TestCase):
    """Verify mathematical invariants in the Module 0 LLM fundamentals lab."""

    def test_kv_cache_reduces_decode_ops_dramatically(self) -> None:
        res = compare_kv_cache_flops(seq_len=2048, gen_tokens=256)
        self.assertLess(res.with_cache_attention_ops, res.no_cache_attention_ops)
        self.assertGreater(res.speedup_ratio, 1000.0)

    def test_thai_token_fertility_higher_than_english(self) -> None:
        res = estimate_thai_token_fertility(english_chars=1000, thai_chars=1000)
        self.assertGreater(res.thai_tokens, res.english_tokens)
        self.assertGreater(res.fertility_multiplier, 2.0)

    def test_fp16_overflows_while_bf16_stays_finite(self) -> None:
        res = simulate_fp16_vs_bf16_overflow(80_000.0)
        self.assertTrue(res.fp16_overflowed)
        self.assertTrue(math.isinf(res.fp16_value))
        self.assertFalse(res.bf16_overflowed)
        self.assertTrue(math.isfinite(res.bf16_value))

    def test_awq_reduces_mse_versus_naive_rtn(self) -> None:
        res = compare_int4_rtn_vs_awq()
        self.assertLess(res.awq_output_mse, res.rtn_output_mse)
        self.assertGreater(res.error_reduction_factor, 2.0)


if __name__ == "__main__":
    unittest.main()
