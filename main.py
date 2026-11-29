#!/usr/bin/env python3
"""POLAR NIGHT GLOBE — news-image-20261129 entry for @zorogoblok.

Copies the pre-rendered entry.png (drawn by gen_image.py, committed in
this repo) into $MAKEFUN_OUTPUT_DIR as entry.png. Standard library only:
the grader runs this in a bare python3.13 image with no third-party
packages, so nothing beyond the stdlib is imported here.
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_size(path):
    """Return (width, height) parsed from the PNG IHDR chunk."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file")
    if head[12:16] != b"IHDR":
        raise ValueError("missing IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        raise ValueError("entry.png is %d bytes, over the 1 MiB limit" % size)
    width, height = read_png_size(SRC)
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError("entry.png is %dx%d, over the 1024x1024 limit"
                         % (width, height))
    with open(SRC, "rb") as src:
        data = src.read()
    if data[:8] != PNG_MAGIC:
        raise ValueError("entry.png failed the PNG magic check")
    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as fh:
        fh.write(data)
    # Verify what we just wrote: same bytes, same size, still a PNG.
    with open(dest, "rb") as fh:
        written = fh.read()
    if written != data or written[:8] != PNG_MAGIC:
        raise ValueError("verification of written entry.png failed")
    print("wrote %s (%dx%d, %d bytes)" % (dest, width, height, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
