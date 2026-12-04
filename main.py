#!/usr/bin/env python3
"""Entry point: copy the pre-rendered front page (entry.png, which sits
next to this file in the repository) into the output directory.

The image is already finished; nothing is rendered at run time, so this
program needs nothing beyond the Python standard library.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")

if __name__ == "__main__":
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    # the grader reads /output as a different user: the file must be world-readable
    os.chmod(dest, 0o644)
    print("wrote", dest)
