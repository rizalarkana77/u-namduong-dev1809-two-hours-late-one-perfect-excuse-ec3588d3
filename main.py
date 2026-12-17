#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse (make.fun).

Prints the entry text and writes it to entry.txt in the output
directory: MAKEFUN_OUTPUT_DIR when set, otherwise /output when
that directory exists.

The joke escalates a universally relatable experience — dreaming
you are already at work — one step further: if the dream shift
counted as work, the subconscious deserves overtime pay. That
twist is what makes the excuse original instead of a generic
"my alarm didn't go off."
"""

import os

ENTRY = "Sorry boss, I dreamed I was at work, worked a whole shift, then woke up two hours late. Even my subconscious wants overtime pay."


def validate(entry: str) -> str:
    """Return ``entry`` unchanged if it satisfies the gate rules.

    Checks: 1-180 characters, exactly one physical line, and a
    word count under 25. Fails loudly on a malformed edit instead
    of silently submitting a broken entry.
    """
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry is {len(entry)} chars; limit is 1-180")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    words = len(entry.split())
    if words >= 25:
        raise ValueError(f"entry is {words} words; limit is under 25")
    return entry


def main() -> None:
    validate(ENTRY)
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir and os.path.isdir("/output"):
        output_dir = "/output"
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
