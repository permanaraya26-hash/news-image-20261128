#!/usr/bin/env python3
"""Entrypoint for the news-image-20261128 bounty.

Checks the bundled front-page image (PNG, at most 1 MiB, at most
1024x1024) and copies it to the output directory as entry.png.
Python 3 standard library only; no network; deterministic.
"""
import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1024 * 1024
MAX_DIM = 1024


def png_size(path):
    """Return (width, height) from the PNG IHDR chunk; raise on bad input."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if head[12:16] != b"IHDR":
        raise ValueError("entry.png has no PNG IHDR chunk")
    return struct.unpack(">II", head[16:24])


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = os.path.join(out_dir, "entry.png")

    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB limit",
              file=sys.stderr)
        return 1
    width, height = png_size(src)
    if width > MAX_DIM or height > MAX_DIM:
        print(f"entry.png is {width}x{height}, over the 1024x1024 limit",
              file=sys.stderr)
        return 1

    with open(src, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, out)
    print(f"entry.png: {width}x{height}, {size} bytes, sha256 {digest}")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
