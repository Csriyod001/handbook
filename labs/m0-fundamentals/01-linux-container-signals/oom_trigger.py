"""Controlled memory allocator to demonstrate Linux cgroup OOMKiller (ExitCode 137)."""

from __future__ import annotations

import argparse
import sys
import time


def allocate_mb(target_mb: int, dry_run: bool = False) -> None:
    """Allocate `target_mb` MiB in 8 MiB chunks so OOM behaviour is observable."""
    if dry_run:
        print(f"[DRY-RUN] Would allocate {target_mb} MiB in 8 MiB chunks.")
        return

    chunks: list[bytearray] = []
    chunk_size = 8 * 1024 * 1024  # 8 MiB
    num_chunks = max(1, target_mb // 8)
    for idx in range(1, num_chunks + 1):
        # Touch pages (write non-zero bytes) so Linux actually commits physical RAM (RSS)
        buf = bytearray(chunk_size)
        for offset in range(0, chunk_size, 4096):
            buf[offset] = 1
        chunks.append(buf)
        print(f"Allocated ~{idx * 8} MiB RSS...", flush=True)
        time.sleep(0.05)

    print(f"Successfully allocated {num_chunks * 8} MiB without OOM.", flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Demonstrate cgroup OOMKiller (ExitCode 137).")
    parser.add_argument("--mb", type=int, default=128, help="Target memory in MiB to allocate.")
    parser.add_argument("--dry-run", action="store_true", help="Print plan without allocating.")
    args = parser.parse_args()
    allocate_mb(args.mb, dry_run=args.dry_run)
    return 0


if __name__ == "__main__":
    sys.exit(main())
