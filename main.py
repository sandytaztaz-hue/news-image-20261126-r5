#!/usr/bin/env python3
"""news-image-20261126-r5 entry point (stdlib only).

Copies the pre-rendered entry.png to the output directory. No third-party
imports: the make.fun sandbox installs nothing.
"""
import os
import shutil
import sys


def main(argv):
    out_dir = None
    if "--output" in argv:
        i = argv.index("--output")
        if i + 1 < len(argv):
            out_dir = argv[i + 1]
    if out_dir is None:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
