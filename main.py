#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse (make.fun).

Prints one short text to the boss after waking up two hours late,
and writes it to /output/entry.txt when that directory exists.

The joke is built on a universally relatable experience — dreaming
you are already at work — pushed one step further: if the dream
shift was real work, the subconscious deserves overtime pay. That
escalation is what makes the excuse original instead of a generic
"my alarm didn't go off."

Gate rules enforced here: UTF-8 text, 1-180 characters, under 25
words, exactly one physical line.
"""

import os

MAX_CHARS = 180
MAX_WORDS = 24  # brief says "under 25 words"

LINE = (
    "Sorry boss, I dreamed I was at work, worked a whole shift, "
    "then woke up two hours late. Even my subconscious wants "
    "overtime pay."
)


def validate(line: str) -> str:
    """Return ``line`` unchanged if it satisfies the entry rules."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars; limit is {MAX_CHARS}"
        )
    words = len(line.split())
    if words > MAX_WORDS:
        raise ValueError(
            f"entry line is {words} words; limit is under 25"
        )
    if line[-1] not in ".!?":
        raise ValueError("entry line must end with terminal punctuation")
    return line


def main() -> None:
    line = validate(LINE)
    print(line)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")


if __name__ == "__main__":
    main()
