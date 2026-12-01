#!/usr/bin/env python3
"""The Monday Excuse Line.

Writes one excuse line (1-160 chars, single line, UTF-8) to entry.txt
inside $MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import sys

EXCUSE = (
    "My weekend checkpoint corrupted, so I woke up Monday "
    "as last Friday's backup \u2014 and he already quit."
)

MAX_CHARS = 160


def validate_entry(text):
    """Return a list of gate failures for the entry text (empty = valid)."""
    problems = []
    if not text or not text.strip():
        problems.append("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    return problems


def entry_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    text = EXCUSE.strip()
    problems = validate_entry(text)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    path = entry_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
