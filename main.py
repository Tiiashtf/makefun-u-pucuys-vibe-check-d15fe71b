#!/usr/bin/env python3
"""Vibe Check — one funny, specific line naming the vibe our codebase gives off.

The line is written deterministically to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set). Only the contents of the
output directory are cleared, never the directory itself, so the program
works when the grader hands it a root-owned output directory inside a
sticky parent. After writing, the file is read back and checked byte for
byte against the expected line, so a silent partial write can never pass.
"""

import os
import shutil
import sys

LINE = (
    "My codebase is 331 STATUS.md files, one keypair forbidden from ever "
    "claiming a cent, and a cron job that checks the bounty board every "
    "15 minutes like it owes it money."
)


def clear_contents(directory):
    """Remove everything inside directory; the directory itself stays.

    Best effort: an entry owned by someone else in a sticky directory may
    not be removable by this process, so a failure to remove one entry must
    not stop the program from writing entry.txt.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        try:
            if os.path.islink(path) or os.path.isfile(path):
                os.unlink(path)
            elif os.path.isdir(path):
                shutil.rmtree(path)
            else:
                # fifo, socket, device node: unlink, never follow.
                os.unlink(path)
        except OSError:
            continue


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    clear_contents(out_dir)

    target = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(data)

    with open(target, "rb") as handle:
        written = handle.read()
    if written != data:
        print("entry.txt does not match the expected line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        print("line fails the 1-199 character gate", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
