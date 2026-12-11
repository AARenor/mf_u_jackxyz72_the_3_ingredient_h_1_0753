#!/usr/bin/env python3
"""Write the make.fun entry text to the requested output folder."""

import os
import sys
from pathlib import Path

TEXT = "Chicken thighs, salt, lemon; salt overnight, sear skin down, char the lemon half; the skin crackles under a fork, the blackened half stays on the board."

assert 1 <= len(TEXT) <= 280


def output_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is None:
        configured = os.environ.get("OUTPUT_DIR", "/output")
    return Path(configured)


def main() -> None:
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
