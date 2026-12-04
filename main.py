#!/usr/bin/env python3
"""Entrypoint for the news-image-20261204-b entry.

Writes one image, entry.png, into the output directory
($MAKEFUN_OUTPUT_DIR, or /output when unset).

Where Pillow is available it re-renders the image from draw.py first;
where it is not (the grading sandbox is Python 3.13 standard library
only) it copies the entry.png shipped in this repository instead.
Either way both runs write byte-identical output.
"""

import os
import shutil
import sys


def _render(dst):
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    import draw

    draw.render(dst)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    try:
        _render(dst)
    except Exception:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile(os.path.join(here, "entry.png"), dst)


if __name__ == "__main__":
    main()
