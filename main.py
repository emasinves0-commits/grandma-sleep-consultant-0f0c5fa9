#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line.

Writes one sentence of at most 25 words to /output/entry.txt. The
chosen job is baby sleep consultant, explained through the rocking,
shushing and stern look a grandma once gave away free, so the work
is recognisable at once and the laugh comes from exhausted parents
now paying for it.
"""
import os

ENTRY = (
    "Grandma, I'm a baby sleep consultant: exhausted parents pay me "
    "for the rocking, shushing and stern look you gave away free."
)

MAX_CHARS = 200
MAX_WORDS = 25
JOB = "baby sleep consultant"


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert len(text.split()) <= MAX_WORDS, "entry over 25 words"
    assert text.strip(), "entry is whitespace only"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert JOB in text, "the modern job must be named plainly"


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
