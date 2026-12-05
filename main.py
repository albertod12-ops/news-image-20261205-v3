"""Sum 32 news front page — color4 entry.

Copy-only entry program: copies the committed entry.png (32 Saturday
stories, tuned for 300px visibility) to the output directory byte-for-byte.
No rendering happens here; the image was rendered locally. Standard library
only, no network, deterministic.
"""

import os
import shutil
import sys


def clear_dir_contents(path):
    """Remove every child inside path, but never path itself (§13).

    The grader bind-mounts the output directory, so deleting the directory
    itself would fail (EBUSY on a mount point) and break the grade run.
    Only the contents are cleared.
    """
    for name in os.listdir(path):
        child = os.path.join(path, name)
        if os.path.isdir(child) and not os.path.islink(child):
            shutil.rmtree(child)
        else:
            os.remove(child)


def copy_entry(src, out_dir):
    """Copy entry.png into out_dir and verify the copy is complete."""
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        raise RuntimeError("entry.png copy incomplete: size mismatch")
    return dst


def main():
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(repo_dir, "entry.png")
    if not os.path.isfile(src):
        raise FileNotFoundError("entry.png not found next to main.py: %s" % src)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # §13: clear only the contents of the output dir, never the dir itself.
    clear_dir_contents(out_dir)
    copy_entry(src, out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
