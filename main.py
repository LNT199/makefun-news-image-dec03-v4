#!/usr/bin/env python3
"""Entry point: renders the front page and writes it to /output/entry.png
(and leaves a copy as entry.png in the working directory)."""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import render_poster

if __name__ == "__main__":
    render_poster.render()
    os.makedirs("/output", exist_ok=True)
    if os.path.abspath(render_poster.OUT) != os.path.abspath("/output/entry.png"):
        shutil.copyfile(render_poster.OUT, "/output/entry.png")
    # the grader reads /output as a different user: the file must be world-readable
    os.chmod("/output/entry.png", 0o644)
    print("wrote /output/entry.png and ./entry.png")
