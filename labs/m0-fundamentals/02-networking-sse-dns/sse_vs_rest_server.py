"""Stdlib HTTP server comparing blocking REST vs Server-Sent Events (SSE) token streaming."""

from __future__ import annotations

import argparse
import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

SAMPLE_TOKENS = [
    "สวัสดี",
    "ครับ",
    "นี่",
    "คือ",
    "การ",
    "สตรีม",
    "โทเคน",
    "แบบ",
    "SSE",
    "ครับ",
]


class StreamingDemoHandler(BaseHTTPRequestHandler):
    """Handles /healthz, /v1/rest, and /v1/stream endpoints."""

    protocol_version = "HTTP/1.1"

    def log_message(self, format: str, *args: object) -> None:  # noqa: A002
        return  # Keep test output clean

    def _parse_params(self) -> tuple[int, float]:
        parsed = urlparse(self.path)
        qs = parse_qs(parsed.query)
        try:
            tokens = max(1, min(32, int(qs.get("tokens", ["8"])[0])))
            delay_ms = max(1, min(500, int(qs.get("delay_ms", ["50"])[0])))
        except ValueError as exc:
            raise ValueError("Query parameters 'tokens' and 'delay_ms' must be integers.") from exc
        return tokens, delay_ms / 1000.0

    def _send_json_error(self, status: int, message: str) -> None:
        body = json.dumps({"error": message}).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        path = urlparse(self.path).path
        if path == "/healthz":
            body = json.dumps({"status": "ok"}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if path == "/v1/rest":
            try:
                tokens, delay_s = self._parse_params()
            except ValueError as exc:
                self._send_json_error(400, str(exc))
                return
            generated: list[str] = []
            for idx in range(tokens):
                time.sleep(delay_s)
                generated.append(SAMPLE_TOKENS[idx % len(SAMPLE_TOKENS)])
            payload = json.dumps(
                {"mode": "rest", "tokens": tokens, "text": "".join(generated)},
                ensure_ascii=False,
            ).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        if path == "/v1/stream":
            try:
                tokens, delay_s = self._parse_params()
            except ValueError as exc:
                self._send_json_error(400, str(exc))
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream; charset=utf-8")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Connection", "close")
            self.end_headers()

            for idx in range(tokens):
                time.sleep(delay_s)
                tok = SAMPLE_TOKENS[idx % len(SAMPLE_TOKENS)]
                event = f'data: {json.dumps({"idx": idx, "token": tok}, ensure_ascii=False)}\n\n'
                self.wfile.write(event.encode("utf-8"))
                self.wfile.flush()

            self.wfile.write(b"data: [DONE]\n\n")
            self.wfile.flush()
            return

        self.send_response(404)
        self.send_header("Content-Length", "0")
        self.end_headers()


def create_server(host: str = "127.0.0.1", port: int = 8080) -> ThreadingHTTPServer:
    """Create a ThreadingHTTPServer bound to host:port."""
    return ThreadingHTTPServer((host, port), StreamingDemoHandler)


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare REST vs SSE streaming TTFT.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()
    server = create_server(args.host, args.port)
    print(f"Listening on http://{args.host}:{args.port} (/v1/rest and /v1/stream)", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
