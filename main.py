#!/usr/bin/env python3
"""Entry point for the vocaine news-image-20261204 entry.

Copies the committed 1024x1024 image to /output/entry.png.
Standard library only; deterministic: the same bytes every run.
"""
import os
import shutil
import struct

MAX_BYTES = 1048576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def validate_png(path):
    """Fail loudly if the committed image breaks the bounty limits."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB cap")
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != PNG_MAGIC:
        raise SystemExit("entry.png is not a PNG")
    width, height = struct.unpack(">II", head[16:24])
    if width > 1024 or height > 1024:
        raise SystemExit(f"entry.png is {width}x{height}, over 1024x1024")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    validate_png(src)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
