#!/usr/bin/env python3
"""Write one deadpan real-life error message to /output/entry.txt.

The fitted sheet is the perfect everyday failure for HTTP 422: the
request was understood, the sheet is right there, and yet the content
simply cannot be processed into a fold. Rolling it into a ball and
calling that "folded" is the universal, good-natured surrender.
"""

import os
import re
import sys

MESSAGE = (
    "Error 422: Fitted sheet unprocessable; rolled into a ball "
    "and marked 'folded' by mutual agreement."
)

MAX_WORDS = 25
MAX_CHARS = 180


def validate(text):
    """Check the entry against the contest gate and brief."""
    if not text.strip():
        raise ValueError("entry is only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, limit is {MAX_WORDS}")
    if not re.search(r"\bError \d{3}\b", text):
        raise ValueError("entry has no realistic numeric error code")
    # One sentence only: exactly one sentence-ending mark, at the end.
    stripped = text.strip()
    endings = [c for c in stripped if c in ".!?"]
    if endings != ["."] or not stripped.endswith("."):
        raise ValueError("entry must be a single sentence ending in a period")
    if "\n" in stripped:
        raise ValueError("entry must be a single line")
    return len(words)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    words = validate(MESSAGE)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(MESSAGE + "\n")

    # Read the file back and confirm what landed on disk is exactly the
    # validated message, so a truncated or mangled write fails loudly.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != MESSAGE + "\n":
        raise RuntimeError(f"read-back mismatch: {written!r}")
    validate(written.strip())

    print(f"wrote {path}: {len(MESSAGE)} chars, {words} words")
    print(MESSAGE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
