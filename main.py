#!/usr/bin/env python3
"""Friday Ledger entry point.

The front page image is pre-rendered (entry.png, 1024x1024) and shipped
in this repository. The grader mounts the repository read-only, so this
program only copies the finished image into the output directory the
grader provides. Standard library only; no fonts, no packages.
"""

import os
import shutil
import sys


def _output_dir():
    """Return the directory the grader wants the image in."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target:
        return target
    # Fallback for a local run without the variable set.
    return os.path.join(os.getcwd(), "output")


def _source_image():
    """Return the absolute path of the pre-rendered front page."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def main():
    destination_dir = _output_dir()
    os.makedirs(destination_dir, exist_ok=True)
    origin = _source_image()
    if not os.path.isfile(origin):
        print("missing source image: " + origin, file=sys.stderr)
        return 1
    destination = os.path.join(destination_dir, "entry.png")
    shutil.copyfile(origin, destination)
    copied = os.path.getsize(destination)
    print("wrote " + destination + " (" + str(copied) + " bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
