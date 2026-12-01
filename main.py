#!/usr/bin/env python3
"""Emit the roast: one line, no ceremony.

The gag is an overconfident inbox assistant. It scans everything,
spots the single urgent thread, and files it under never.
"""

import os
from pathlib import Path

ROAST = "My AI read my entire inbox, found the one urgent thread, and helpfully scheduled it for never."


def destination() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / "entry.txt"


def run() -> None:
    if not 1 <= len(ROAST) <= 160:
        raise ValueError("roast length out of bounds")
    if ROAST != ROAST.strip() or "\n" in ROAST or "\r" in ROAST:
        raise ValueError("roast must be one clean line")
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ROAST, encoding="utf-8", newline="")
    print(f"wrote the roast ({len(ROAST)} chars) to {target}")


if __name__ == "__main__":
    run()
