#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line (v3).

Writes exactly one line of text -- the thirsty houseplant's message
to its owner after a week without water -- to entry.txt.

Stdlib only. The output directory is taken from MAKEFUN_OUTPUT_DIR
(default /output). Only the file created by this program is chmodded;
the output directory itself is never touched.
"""

import os
import sys

LINE = "Seven days dry, and my leaves are auditioning for autumn. It's June."


def main() -> int:
    # Guard the bounty constraints before writing anything.
    words = LINE.split()
    if len(LINE.encode("utf-8")) > 140 or len(words) > 20:
        raise SystemExit("line exceeds bounty limits")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Create the directory only if it is missing; never chmod it.
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # Write bytes explicitly: no trailing newline, UTF-8, exact content.
    data = LINE.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
