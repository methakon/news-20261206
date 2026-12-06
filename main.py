#!/usr/bin/env python3
"""Write the finished 6 December 2026 front page to /output/entry.png.

The competition asks for one program that writes one image into the output
directory, with no network, and with two runs that must write identical bytes.
This program therefore carries the page it drew (page.png, beside this file)
and copies it into place. Copying is byte-stable by construction: one source
file, one target, nothing that depends on a clock, a locale, a random seed or a
network read.

It also refuses to ship a file the sealed gate would reject, so a local run
fails loudly instead of submitting something the scorer drops: it re-reads the
PNG's own IHDR block to confirm the bytes really are a PNG inside the pixel
limit, and checks the byte count against the gate's one-mebibyte ceiling.

    MAKEFUN_OUTPUT_DIR=./out python3 main.py
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "page.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
TARGET = os.path.join(OUT_DIR, "entry.png")

MAX_BYTES = 1048576
MAX_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_size(handle):
    """Return (width, height) read from the PNG's IHDR, or None if not a PNG."""
    head = handle.read(24)
    if len(head) < 24:
        return None
    if head[:8] != PNG_MAGIC:
        return None
    if head[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", head[16:24])


def main():
    if not os.path.isfile(SOURCE):
        print("page.png is missing beside main.py", file=sys.stderr)
        return 2

    os.makedirs(OUT_DIR, exist_ok=True)
    if not os.access(OUT_DIR, os.W_OK):
        print("OUT_DIR is not writable: %s" % OUT_DIR, file=sys.stderr)
        return 3
    shutil.copyfile(SOURCE, TARGET)

    problems = []
    size = os.path.getsize(TARGET)
    if size > MAX_BYTES:
        problems.append("%d bytes is over the %d byte ceiling" % (size, MAX_BYTES))

    with open(TARGET, "rb") as handle:
        dims = read_png_size(handle)
    if dims is None:
        problems.append("the file is not a PNG")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        problems.append("%dx%d is over %dx%d" % (dims[0], dims[1], MAX_SIDE, MAX_SIDE))

    if problems:
        for problem in problems:
            print("entry.png refused: " + problem, file=sys.stderr)
        return 1

    if dims is None:
        print("entry.png refused: no readable image size", file=sys.stderr)
        return 1

    print("wrote %s (%d bytes, %dx%d)" % (TARGET, size, dims[0], dims[1]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
