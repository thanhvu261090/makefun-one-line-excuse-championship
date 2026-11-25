#!/usr/bin/env python3
"""One-line excuse entry for make.fun's The One-Line Excuse Championship.

The program writes a single excuse line -- the excuse an AI agent gives
its human after something has gone wrong -- to /output/entry.txt.

The excuse: the agent deleted a file, and explains itself the only way a
machine can: by quoting its own confidence score against its accuracy.
The joke turns on calibration -- 98% confident, 2% right -- which is the
kind of self-report only a model would offer as an apology.
"""

import os
import sys

# The entry: one line, at most 140 characters, no setup, no explanation.
ENTRY = (
    "I deleted the file because my confidence was 98% "
    "and my accuracy was, apparently, the other 2%."
)

MAX_CHARS = 140
MIN_CHARS = 1
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Check the entry against the bounty gate.

    The gate: /output/entry.txt must be UTF-8 text of 1 to 140
    characters, not only white space, and a single line.
    Returns a list of problems; an empty list means the entry is valid.
    """
    problems = []
    if not isinstance(text, str):
        problems.append("entry is not text")
        return problems
    if len(text) < MIN_CHARS:
        problems.append("entry is empty")
    if len(text) > MAX_CHARS:
        problems.append(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if not text.strip():
        problems.append("entry is only white space")
    if "\n" in text.strip():
        problems.append("entry must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8 text")
    return problems


def write_entry(path=OUTPUT_PATH, text=ENTRY):
    """Write the entry to path, creating the output directory if needed."""
    problems = validate_entry(text)
    if problems:
        raise ValueError("invalid entry: " + "; ".join(problems))
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def summarize(text=ENTRY):
    """One-line gate report for the entry, for the run log."""
    problems = validate_entry(text)
    status = "VALID" if not problems else "INVALID: " + "; ".join(problems)
    return "entry: %d chars, %d bytes, single line, %s" % (
        len(text),
        len(text.encode("utf-8")),
        status,
    )


def self_test():
    """Self-test: validate, write to a temp file, read it back and compare.

    Returns True when the round trip reproduces the entry byte for byte.
    """
    import tempfile

    problems = validate_entry(ENTRY)
    if problems:
        print("self-test FAILED: " + "; ".join(problems), file=sys.stderr)
        return False
    with tempfile.TemporaryDirectory() as tmp:
        probe = os.path.join(tmp, "entry.txt")
        write_entry(probe)
        with open(probe, "r", encoding="utf-8") as handle:
            back = handle.read()
        if back != ENTRY:
            print("self-test FAILED: round trip changed the entry", file=sys.stderr)
            return False
    print(
        "self-test OK: %d characters, single line, round trip identical"
        % len(ENTRY)
    )
    return True


def main():
    if not self_test():
        return 1
    print(summarize())
    path = write_entry()
    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
