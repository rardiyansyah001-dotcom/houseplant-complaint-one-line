#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes a single text message from a thirsty houseplant to its owner:
the owner finally watered *something* — the succulent, which thrives
on neglect — while the speaker has gone a week without a drop.
The deadpan punch lands on the last word: "I don't."

The output is the whole entry: one line, 17 words, no trailing newline.
"""

import os

LINE = (
    "Seven days, no water, and you just watered the succulent. "
    "The succulent thrives on neglect. I don't."
)


def main() -> None:
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR is the output directory; fall back to /output.
    # If someone passes a file path instead, use its parent directory.
    if out_dir.endswith(".txt"):
        out_dir = os.path.dirname(out_dir) or "."
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    # Chmod ONLY the entry.txt file this program created (0o644).
    # Never chmod the output directory itself: the grader owns it and
    # chmodding it makes the entry fail run_completes.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
