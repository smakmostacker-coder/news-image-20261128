#!/usr/bin/env python3
"""Entry point for the news-image-20261128 make.fun submission.

The entry image is committed in this repository (entry.png, drawn by
make_image.py with Pillow at build time). This program copies it byte
for byte to the output directory. Standard library only, no network.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE = "entry.png"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    source = os.path.join(HERE, IMAGE)
    target = os.path.join(out_dir, IMAGE)
    shutil.copyfile(source, target)
    print(f"copied {source} -> {target} "
          f"({os.path.getsize(target)} bytes)")


if __name__ == "__main__":
    sys.exit(main())
