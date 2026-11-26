#!/usr/bin/env python3
"""Entry program for the news-image-20261126 competition.

Writes the finished front-page image for Thursday 26 November 2026 to
the grading output directory. The image itself was rendered in the
build session (see render.py in the build workspace) and is shipped in
this repository as entry.png; this program only copies it, so the two
grading runs always write identical bytes.

Standard library only: no network, no extra packages, no fonts.
The output directory is MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os
import shutil
import sys


def repo_dir():
    """Directory holding this file (the repository root at grading)."""
    return os.path.dirname(os.path.abspath(__file__))


def output_dir():
    """Where the grader expects the image."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    """Copy the shipped image to the grading output directory."""
    src = os.path.join(repo_dir(), "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    dst_dir = output_dir()
    os.makedirs(dst_dir, exist_ok=True)
    dst = os.path.join(dst_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
