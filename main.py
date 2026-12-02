#!/usr/bin/env python3
"""Write the houseplant's one-line text message to the output file.

The line is a dry, deadpan accusation from a thirsty houseplant to its
owner: the owner has refilled their coffee twice today while the plant
has not had a drink since Tuesday.
"""

import os
import sys

LINE = "You've refilled your coffee twice today. I haven't had a drink since Tuesday. Priorities noted."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is empty", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    if not os.path.isdir(out_dir):
        print(f"output path is not a directory: {out_dir}", file=sys.stderr)
        return 1
    entry_path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    if not 1 <= len(data) <= 140 or len(LINE.split()) > 20:
        print("line fails the 1-140 char / 20 word gate", file=sys.stderr)
        return 1
    old_umask = os.umask(0o022)
    try:
        with open(entry_path, "wb") as fh:
            fh.write(data)
    finally:
        os.umask(old_umask)
    os.chmod(entry_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
