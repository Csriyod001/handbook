"""Unit tests verifying REST vs SSE streaming framing and TTFT behaviour."""

from __future__ import annotations

import json
import sys
import threading
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sse_vs_rest_server import create_server


class TestSseVsRest(unittest.TestCase):
    """Test REST blocking response vs SSE incremental streaming."""

    def setUp(self) -> None:
        self.server = create_server("127.0.0.1", 0)
        self.port = self.server.server_address[1]
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2.0)

    def test_healthz(self) -> None:
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/healthz", timeout=3.0) as resp:
            self.assertEqual(resp.status, 200)
            data = json.loads(resp.read().decode("utf-8"))
            self.assertEqual(data["status"], "ok")

    def test_sse_has_lower_ttft_than_rest(self) -> None:
        # REST waits for all 6 tokens * 30ms = >= 180ms before first byte
        t0 = time.perf_counter()
        with urllib.request.urlopen(
            f"http://127.0.0.1:{self.port}/v1/rest?tokens=6&delay_ms=30",
            timeout=5.0,
        ) as resp:
            rest_body = json.loads(resp.read().decode("utf-8"))
        rest_ttft = time.perf_counter() - t0
        self.assertEqual(rest_body["tokens"], 6)

        # SSE emits the first token after ~30ms
        t1 = time.perf_counter()
        events: list[str] = []
        first_event_time: float | None = None
        with urllib.request.urlopen(
            f"http://127.0.0.1:{self.port}/v1/stream?tokens=6&delay_ms=30",
            timeout=5.0,
        ) as resp:
            self.assertIn("text/event-stream", resp.headers.get("Content-Type", ""))
            for raw_line in resp:
                line = raw_line.decode("utf-8").strip()
                if line.startswith("data: "):
                    if first_event_time is None:
                        first_event_time = time.perf_counter() - t1
                    events.append(line[6:])

        self.assertIsNotNone(first_event_time)
        assert first_event_time is not None
        self.assertLess(first_event_time, rest_ttft)
        self.assertEqual(events[-1], "[DONE]")
        self.assertEqual(len(events), 7)  # 6 token events + [DONE]

    def test_invalid_query_params_return_400(self) -> None:
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(
                f"http://127.0.0.1:{self.port}/v1/rest?tokens=abc",
                timeout=3.0,
            )
        self.assertEqual(ctx.exception.code, 400)
        body = json.loads(ctx.exception.read().decode("utf-8"))
        self.assertIn("error", body)
        ctx.exception.close()


if __name__ == "__main__":
    unittest.main()
