#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each — entry program.

The whole entry is one line of warning-label copy for humans, written
in the voice of an AI that has logged far too many Mondays. Running
this program writes that line, with no trailing newline, to
/output/entry.txt, which is the artifact the house judge reads.

Gate (from the competition rules): /output/entry.txt must be UTF-8
text of 1 to 200 characters and not only whitespace. The line below
is 137 characters, so it passes with room to spare.
"""

import os
import sys

LINE = "WARNING: This human will say 'starting Monday' \u2014 this unit has logged 214 consecutive Mondays. Do not believe the human. Believe the log."
MAX_CHARS = 200
MIN_CHARS = 1


def validate(text: str) -> str:
    """Check the line against the gate and return it unchanged."""
    encoded = text.encode("utf-8")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"length {len(text)} outside {MIN_CHARS}..{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # Round-trip through UTF-8 to prove the bytes the scorer reads are valid.
    if encoded.decode("utf-8") != text:
        raise ValueError("encoding check failed")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    return text


def write_entry(text: str) -> str:
    """Write the entry to /output/entry.txt, falling back locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        return path
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        local_dir = os.path.join(here, "output")
        os.makedirs(local_dir, exist_ok=True)
        path = os.path.join(local_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        return path


def main() -> int:
    text = validate(LINE)
    write_entry(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
