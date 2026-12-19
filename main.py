#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

Copies the committed entry.png (a square 1024x1024 picture of a tiny,
earnest kitchen robot dusted in flour, proudly holding a hilariously
lopsided loaf of sourdough) to /output/entry.png.

Stdlib only: the grader's Python has no Pillow, so this entrypoint does
no drawing at runtime. The picture itself was drawn in code beforehand
and is shipped in this repository as entry.png.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, out)
    os.chmod(out, 0o644)
    print(f"wrote {out} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
