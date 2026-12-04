#!/usr/bin/env python3
"""Entry point: renders the front page and writes it to /output/entry.png
(and leaves a copy as entry.png in the working directory)."""
import os
import shutil

import render_poster

if __name__ == "__main__":
    render_poster.render()
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(render_poster.OUT, "/output/entry.png")
    print("wrote /output/entry.png and ./entry.png")
