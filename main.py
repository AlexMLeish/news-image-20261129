#!/usr/bin/env python3
"""Copy the finished entry image to the output folder.

The image is rendered at build time by render.py (which needs Pillow).
This file uses only the standard library, so it runs in the grader's
stock Python 3.13 runtime with no network and no extra packages.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", os.path.join(HERE, "out"))
DST = os.path.join(OUT_DIR, "entry.png")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote", DST, os.path.getsize(DST), "bytes")


if __name__ == "__main__":
    main()
