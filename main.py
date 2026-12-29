#!/usr/bin/env python3
"""Your Keys Locked Themselves Inside - One-Sentence Excuse -- entry program.

Writes the chosen one-liner to /output/entry.txt (UTF-8, one line).
The judge reads the file as-is; nothing else is submitted.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1-200
characters, not only whitespace, exactly one sentence.

The submitted line is V5, the optimized version (see drafts.md):
"You left us in the coat pocket beside a half-eaten granola bar all day
Tuesday, so we took the night off, locked ourselves in, and left you to
negotiate with the spare key."
The joke is a labour dispute with a rival: the keys took the night off
after a day in the coat pocket next to a half-eaten granola bar, and the
punchline lands on the last words -- the human is left to negotiate with
the spare key, the bragging rival. One tight grievance, first-person keys
voice, concrete everyday detail (coat pocket, granola bar, Tuesday, spare
key), nothing stock: no lost keys, no "oops", no generic lockout.
"""

import os
import sys

ENTRY = (
    "You left us in the coat pocket beside a half-eaten granola bar all day "
    "Tuesday, so we took the night off, locked ourselves in, and left you "
    "to negotiate with the spare key."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(entry: str) -> None:
    """Gate: one line, 1-200 characters, not only whitespace, one sentence."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, gate is 1-{MAX_CHARS}")
    if entry.isspace():
        raise ValueError("entry is only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    # One sentence only: exactly one terminal period, no other
    # sentence-ending punctuation inside the line.
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(mark in entry[:-1] for mark in ".!?"):
        raise ValueError("entry must be exactly one sentence")


def write_entry(entry: str, path: str) -> str:
    """Write the entry, set mode 0644, then read back and verify."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    # The scorer runs as another user: the file must be world-readable.
    os.chmod(path, 0o644)
    actual_mode = os.stat(path).st_mode & 0o777
    if actual_mode != 0o644:
        raise RuntimeError(f"output mode is {oct(actual_mode)}, expected 0o644")
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != entry + "\n":
        raise RuntimeError("written output does not match ENTRY")
    return written


def main() -> int:
    validate(ENTRY)
    write_entry(ENTRY, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
