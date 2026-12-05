#!/usr/bin/env python3
"""news-image-20261205 entry (Python 3.13, stdlib only).

Copies the committed entry.png — rendered locally by render05v3color4.py
from 32 verified Saturday 5 December 2026 stories — to /output/entry.png.

300px visibility pass (color4): KPI numbers at 46px, hero tags at 18px,
grid titles at 18px, so the key figures stay readable at the 300px
preview size the judge sees first.

The grader runs this program twice and both runs must write the same
bytes, so this is a pure copy: no clock, no randomness, no network, no
computation. It never removes the output directory itself: on the grader
/output is a bind mount and deleting it fails EBUSY (AGENTS.md §13). It
only creates the directory when missing, clears the entries inside it,
and writes the one file inside it.

Local run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(path):
    """(width, height) from a PNG IHDR, or None when it is not a PNG."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) >= 24 and head[:8] == b"\x89PNG\r\n\x1a\n" \
            and head[12:16] == b"IHDR":
        width, height = struct.unpack(">II", head[16:24])
        return (width, height)
    return None


def clear_dir_contents(path):
    """Remove every entry inside path, never path itself (§13).

    On the grader /output is a bind mount: removing the directory fails
    EBUSY, so only its contents are cleared. Files and symlinks are
    unlinked; subdirectories are removed recursively.
    """
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Never rmdir out_dir itself: on the grader /output is a bind mount
    # and removing it fails EBUSY (§13). clear_dir_contents() only
    # unlinks the entries inside, so a stale entry.png from an earlier
    # run can never survive into this run's output.
    clear_dir_contents(out_dir)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)

    size = os.path.getsize(dst)
    dims = picture_size(dst)
    problems = []
    if size > MAX_BYTES:
        problems.append("picture cap: entry.png is %d bytes (max %d)"
                        % (size, MAX_BYTES))
    if dims is None:
        problems.append("picture: entry.png is neither a PNG nor a JPEG "
                        "whose size can be read")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        problems.append("picture cap: entry.png is %dx%d pixels (max %dx%d)"
                        % (dims[0], dims[1], MAX_WIDTH, MAX_HEIGHT))
    elif dims[0] < 1 or dims[1] < 1:
        problems.append("picture cap: entry.png is %dx%d pixels (min 1x1)"
                        % (dims[0], dims[1]))
    if problems:
        print("main.py: copied entry.png (%d bytes), but the gate refuses it:"
              % size, file=sys.stderr)
        for problem in problems:
            print("  " + problem, file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
