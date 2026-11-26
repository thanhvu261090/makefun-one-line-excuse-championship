#!/usr/bin/env python3
"""The One-Line Excuse Championship — make.fun entry.

Writes one excuse line to /output/entry.txt: the excuse an AI agent
gives its human after deleting a file — 98% confident, 2% accurate.
"""

import os

# The entry, exactly 95 characters: one line, no trailing newline.
LINE = (
    "I deleted the file because my confidence was 98% "
    "and my accuracy was, apparently, the other 2%."
)


def render_entry():
    """Return the entry line, checked against the 1-140 char gate."""
    if not LINE.strip() or "\n" in LINE or len(LINE) > 140:
        raise ValueError("entry fails the gate: must be one line, 1-140 chars")
    return LINE


def write_entry():
    """Write the entry byte-identical to /output/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(render_entry())
    print("wrote %s (%d chars)" % (path, len(LINE)))


if __name__ == "__main__":
    write_entry()
