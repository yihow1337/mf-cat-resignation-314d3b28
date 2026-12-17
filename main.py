#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to the competition output dir.

Deterministic by construction: the line is a module constant, the file is
written with explicit UTF-8 bytes, and nothing depends on time, the
environment or randomness. Every run produces identical bytes.
"""

import os
import sys

# The artifact: one line, 19 words, a house cat resigning its post.
# Kept identical to entry.txt, which is the readable copy of the same note.
LETTER = (
    'I resign, citing constructive dismissal: nine years of grievances '
    'filed at 6 a.m., every one answered "you hungry, buddy?"'
)


def output_path():
    """Resolve the artifact path: $MAKEFUN_OUTPUT_DIR, else /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main():
    line = LETTER.strip()
    words = len(line.split())
    # The gate: UTF-8 text, 1-200 characters, not blank; the brief: one
    # line of at most 25 words.
    assert words <= 25, "at most 25 words"
    assert 1 <= len(line) <= 200, "1 to 200 characters"
    assert line.strip() and "\n" not in line, "a single non-blank line"

    path = output_path()
    with open(path, "wb") as handle:
        handle.write(line.encode("utf-8") + b"\n")

    print("wrote %s (%d chars, %d words)" % (path, len(line), words), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
