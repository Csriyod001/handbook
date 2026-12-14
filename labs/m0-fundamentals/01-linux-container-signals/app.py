"""Minimal worker process demonstrating PID 1 SIGTERM graceful shutdown."""

from __future__ import annotations

import os
import signal
import sys
import time

_RUNNING = True


def _handle_sigterm(signum: int, _frame: object) -> None:
    global _RUNNING
    print(
        f"[PID {os.getpid()}] Received signal {signum} (SIGTERM). "
        "Draining in-flight work and shutting down gracefully...",
        flush=True,
    )
    _RUNNING = False


def main() -> int:
    signal.signal(signal.SIGTERM, _handle_sigterm)
    signal.signal(signal.SIGINT, _handle_sigterm)
    print(f"[PID {os.getpid()}] Worker started (UID={os.getuid()}). Waiting for SIGTERM...", flush=True)

    while _RUNNING:
        time.sleep(0.2)

    print(f"[PID {os.getpid()}] Graceful shutdown complete in <200ms.", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
