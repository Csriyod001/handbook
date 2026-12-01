"""
LiteLLM Proxy PDPA Guardrail Callback (`pdpa_guardrail.py`)
===========================================================
Single Source of Truth for **Layer-1 Fast Regex Pre-Filter & Non-Streaming Output Redactor**
inside a Defense-in-Depth Thai PDPA architecture:
  - Normalizes Unicode NFKC, strips zero-width characters (`\\u200b\\u200c\\u200d\\ufeff`),
    folds Thai numerals (`๐-๙` -> `0-9`), and standardizes en/em-dashes (`–—−` -> `-`)
    before matching to prevent obfuscation bypasses.
  - Uses digit boundaries `(?<!\\d)...(?!\\d)` (not `\\b`) so Thai contiguous scripts
    without whitespace (e.g. `เลขบัตร1100701234561ครับ`) are redacted reliably.
  - 13-digit Thai National IDs (formatted or contiguous) -> `<THAI_ID_REDACTED>`
  - 10-digit Thai mobile phone numbers (`06x`/`08x`/`09x`) -> `<THAI_PHONE_REDACTED>`
  - Modulo-11 checksum validation helper (`validate_thai_id_checksum`)
  - Input redaction (`async_pre_call_hook`) + non-streaming output redaction
    (`async_post_call_success_hook`).

Scope & Defense-in-Depth Note:
  Regex masking is **Layer-1** (sub-millisecond pre-filter for structured IDs/phones).
  Production PDPA compliance requires pairing Layer-1 with:
    - Layer-2: Multilingual NER / Presidio / WangchanBERTa for unstructured PII (names, addresses)
    - Layer-3: Sliding-window SSE chunk buffer (e.g. 24-char lookbehind) for streaming output
      redaction so IDs split across token chunks cannot bypass stateless per-chunk regex, plus
      immutable audit logs.

Runs standalone inside Kubernetes LiteLLM Proxy (`/app/pdpa_guardrail.py` mounted via ConfigMap)
via `litellm_settings.callbacks: ["pdpa_guardrail.proxy_handler_instance"]`, and is also imported
by `mock_vllm_server.app` for zero-duplication resilience testing.
"""

from __future__ import annotations

import re
import unicodedata
from typing import Any, Dict, List, Literal, Optional, Tuple, Union

try:
    from litellm.integrations.custom_logger import CustomLogger  # type: ignore
except ImportError:  # Standalone mode when running offline unit tests without litellm

    class CustomLogger:  # type: ignore[no-redef]
        """Minimal stub mirroring litellm.integrations.custom_logger.CustomLogger."""


class PDPAPIIMasker:
    """
    Layer-1 Fast Regex PDPA Pre-Filter aligned with OWASP Top 10 for LLM Applications (2025):
      - LLM02:2025 Sensitive Information Disclosure
      - Normalizes NFKC, zero-width chars, Thai numerals, and Unicode dashes before matching
      - Redacts 13-digit Thai National IDs (including Thai contiguous text) -> <THAI_ID_REDACTED>
      - Redacts 10-digit Thai mobile phone numbers -> <THAI_PHONE_REDACTED>
    """

    _ZERO_WIDTH_RE = re.compile(r"[\u200b\u200c\u200d\ufeff]")
    _THAI_DIGIT_TABLE = str.maketrans("๐๑๒๓๔๕๖๗๘๙–—−", "0123456789---")

    THAI_ID_PATTERN = re.compile(
        r"(?<!\d)[1-8](?:[-\s]?\d{4}[-\s]?\d{5}[-\s]?\d{2}[-\s]?\d|\d{12})(?!\d)"
    )
    THAI_PHONE_PATTERN = re.compile(
        r"(?<![\d.])(?:0|\+?66[-\s]?)[689]\d[-\s]?\d{3}[-\s]?\d{4}(?!\d)"
    )

    @classmethod
    def normalize_text(cls, text: str) -> str:
        """Normalize NFKC, strip zero-width chars, fold Thai numerals, and unify dashes."""
        normalized = unicodedata.normalize("NFKC", text)
        normalized = cls._ZERO_WIDTH_RE.sub("", normalized)
        return normalized.translate(cls._THAI_DIGIT_TABLE)

    @classmethod
    def validate_thai_id_checksum(cls, digits_only: str) -> bool:
        """
        Verifies the Modulo-11 check digit (13th digit) of a Thai National ID:
          S = sum(d_i * (14 - i) for i in 1..12)
          check_digit = (11 - (S % 11)) % 10
        """
        normalized = cls.normalize_text(digits_only)
        clean = re.sub(r"\D", "", normalized)
        if len(clean) != 13 or clean[0] in ("0", "9"):
            return False
        total = sum(int(clean[i]) * (13 - i) for i in range(12))
        check_digit = (11 - (total % 11)) % 10
        return check_digit == int(clean[12])

    @classmethod
    def mask_text(cls, text: str, strict_checksum: bool = False) -> Tuple[str, int]:
        """Returns (masked_text, redaction_count).

        Pre-normalizes text (NFKC, zero-width stripping, Thai digit folding, dash unification)
        before applying digit-boundary regex patterns.

        When strict_checksum=True, only 13-digit matches passing the Thai Modulo-11
        check digit are redacted (reducing false positives on bank/order IDs).
        When strict_checksum=False (default fail-safe mode), all structural matches
        are redacted to protect typoed customer IDs under PDPA.
        """
        normalized = cls.normalize_text(text)
        redactions = 0

        def _replace_id(match: re.Match[str]) -> str:
            nonlocal redactions
            candidate = match.group(0)
            if strict_checksum and not cls.validate_thai_id_checksum(candidate):
                return candidate
            redactions += 1
            return "<THAI_ID_REDACTED>"

        def _replace_phone(match: re.Match[str]) -> str:
            nonlocal redactions
            redactions += 1
            return "<THAI_PHONE_REDACTED>"

        masked = cls.THAI_ID_PATTERN.sub(_replace_id, normalized)
        masked = cls.THAI_PHONE_PATTERN.sub(_replace_phone, masked)
        return masked, redactions

    @classmethod
    def mask_messages(
        cls,
        messages: List[Dict[str, Any]],
        strict_checksum: bool = False,
    ) -> Tuple[List[Dict[str, Any]], int]:
        """Returns deep-copied messages with string and multimodal text PII masked."""
        total_redactions = 0
        sanitized: List[Dict[str, Any]] = []
        for msg in messages:
            if not isinstance(msg, dict):
                sanitized.append(msg)
                continue
            content = msg.get("content")
            if content is None:
                sanitized.append({**msg, "content": None})
            elif isinstance(content, str):
                masked_content, count = cls.mask_text(content, strict_checksum=strict_checksum)
                total_redactions += count
                sanitized.append({**msg, "content": masked_content})
            elif isinstance(content, list):
                masked_parts: List[Any] = []
                for part in content:
                    if (
                        isinstance(part, dict)
                        and part.get("type") == "text"
                        and isinstance(part.get("text"), str)
                    ):
                        masked_text, count = cls.mask_text(
                            part["text"], strict_checksum=strict_checksum
                        )
                        total_redactions += count
                        masked_parts.append({**part, "text": masked_text})
                    else:
                        masked_parts.append(part)
                sanitized.append({**msg, "content": masked_parts})
            else:
                masked_content, count = cls.mask_text(
                    str(content), strict_checksum=strict_checksum
                )
                total_redactions += count
                sanitized.append({**msg, "content": masked_content})
        return sanitized, total_redactions


class PDPACustomGuardrail(CustomLogger):
    """
    Layer-1 Fast Regex PDPA Guardrail executing in LiteLLM pre-call and post-call phases.

    Note on Streaming Output:
      `async_post_call_success_hook` sanitizes complete non-streaming responses (`choices[].message.content`
      and `choices[].text`). For SSE streaming (`stream=True`), token chunks can split PII across
      chunk boundaries; production deployments should pair this Layer-1 filter with a sliding-window
      chunk buffer (`async_post_call_streaming_iterator_hook`) plus Layer-2 NER (e.g., Presidio).
    """

    async def async_pre_call_hook(
        self,
        user_api_key_dict: Any,
        cache: Any,
        data: Dict[str, Any],
        call_type: Literal[
            "completion",
            "text_completion",
            "embeddings",
            "image_generation",
            "moderation",
            "audio_transcription",
            "pass_through_endpoint",
            "rerank",
        ],
        **kwargs: Any,
    ) -> Optional[Union[Exception, str, Dict[str, Any]]]:
        """Masks Thai PII across chat `messages` or `prompt` before cache lookup or backend dispatch."""
        messages = data.get("messages")
        redactions = 0
        if isinstance(messages, list):
            sanitized_messages, redactions = PDPAPIIMasker.mask_messages(messages)
            data["messages"] = sanitized_messages
        elif isinstance(data.get("prompt"), str):
            sanitized_prompt, redactions = PDPAPIIMasker.mask_text(data["prompt"])
            data["prompt"] = sanitized_prompt

        metadata = data.setdefault("metadata", {})
        if isinstance(metadata, dict):
            metadata["pdpa_redactions"] = redactions
        return data

    async def async_post_call_success_hook(
        self,
        data: Dict[str, Any],
        user_api_key_dict: Any,
        response: Any,
    ) -> Any:
        """Redacts Thai PII from non-streaming model outputs before returning to the client."""
        total_output_redactions = 0
        choices = response.get("choices") if isinstance(response, dict) else getattr(response, "choices", None)

        if isinstance(choices, list):
            for choice in choices:
                if isinstance(choice, dict):
                    msg = choice.get("message")
                    if isinstance(msg, dict) and isinstance(msg.get("content"), str):
                        masked, count = PDPAPIIMasker.mask_text(msg["content"])
                        msg["content"] = masked
                        total_output_redactions += count
                    elif isinstance(choice.get("text"), str):
                        masked, count = PDPAPIIMasker.mask_text(choice["text"])
                        choice["text"] = masked
                        total_output_redactions += count
                else:
                    msg = getattr(choice, "message", None)
                    content = getattr(msg, "content", None) if msg is not None else None
                    if isinstance(content, str):
                        masked, count = PDPAPIIMasker.mask_text(content)
                        msg.content = masked
                        total_output_redactions += count
                    else:
                        text = getattr(choice, "text", None)
                        if isinstance(text, str):
                            masked, count = PDPAPIIMasker.mask_text(text)
                            choice.text = masked
                            total_output_redactions += count

        if isinstance(data, dict):
            metadata = data.setdefault("metadata", {})
            if isinstance(metadata, dict):
                metadata["pdpa_output_redactions"] = total_output_redactions
        return response


proxy_handler_instance = PDPACustomGuardrail()
