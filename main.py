#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny commit message (a single sentence) to entry.txt
in the output directory the grader names.
"""

import os

LINE = (
    "Refactored the error messages at 3 a.m. because nobody asked, "
    "rewrote them all as encouragement, and now the app fails with "
    "the warmth of a supportive friend."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 160 characters, not only
    # whitespace; fail loudly here instead of shipping a bad entry.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
