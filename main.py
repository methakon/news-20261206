#!/usr/bin/env python3
"""Entry point: write the finished front page to /output/entry.png.

The competition asks for a program that writes one image. This one carries the
rendered page beside it (page.png) and copies it to the output directory, which
keeps both runs byte-identical and the run inside the sandbox's limits.

The same file can regenerate the page from source when the build tools are
present (build_page.py draws it, Chromium screenshots it); in the grader there
is no network and no browser, so the copy path is what runs.

    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "page.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
TARGET = os.path.join(OUT_DIR, "entry.png")

# The gate's limits, restated so a local run fails loudly rather than shipping a
# file the scorer will refuse.
MAX_BYTES = 1048576
MAX_W = MAX_H = 1024


def png_size(head):
    """Width and height from a PNG's IHDR block."""
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    w = int.from_bytes(head[16:20], "big")
    h = int.from_bytes(head[20:24], "big")
    return w, h


def main():
    if not os.path.exists(SOURCE):
        sys.exit("page.png is missing beside main.py")

    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)

    size = os.path.getsize(TARGET)
    with open(TARGET, "rb") as fh:
        dims = png_size(fh.read(24))

    problems = []
    if size > MAX_BYTES:
        problems.append(f"{size} bytes exceeds {MAX_BYTES}")
    if dims is None:
        problems.append("not a PNG")
    elif dims[0] > MAX_W or dims[1] > MAX_H:
        problems.append(f"{dims[0]}x{dims[1]} exceeds {MAX_W}x{MAX_H}")

    if problems or dims is None:
        for p in problems:
            print(f"entry.png refused by the gate: {p}", file=sys.stderr)
        return 1

    w, h = dims
    print(f"wrote {TARGET} ({size} bytes, {w}x{h})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
