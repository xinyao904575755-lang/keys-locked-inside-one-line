#!/usr/bin/env python3
"""Test harness for the keys-locked-inside entry.

Runs main.py, then checks /output/entry.txt against the competition gate:
exactly one sentence, 1-200 characters, ending with the spare-key
negotiation punchline, and readable by every user (mode 0644).
Exits 0 only if every check passes.

Usage: python3 verify_entry.py
"""

import os
import subprocess
import sys

OUTPUT_PATH = "/output/entry.txt"

# The V5 line, copied here so the harness can assert exact equality.
EXPECTED = (
    "You left us in the coat pocket beside a half-eaten granola bar all day "
    "Tuesday, so we took the night off, locked ourselves in, and left you "
    "to negotiate with the spare key."
)


def check(condition: bool, label: str) -> None:
    """Print one check result; fail fast with a clear label."""
    print(f"[{'PASS' if condition else 'FAIL'}] {label}")
    if not condition:
        sys.exit(1)


def main() -> int:
    result = subprocess.run(
        [sys.executable, "main.py"],
        capture_output=True,
        text=True,
        cwd=os.path.dirname(os.path.abspath(__file__)),
    )
    check(result.returncode == 0, "main.py exits 0")

    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        content = handle.read()

    check(content == EXPECTED + "\n", "output is the V5 line plus newline")
    line = content.rstrip("\n")
    check("\n" not in line and "\r" not in line, "output is a single line")
    check(1 <= len(line) <= 200, f"line is 1-200 chars (got {len(line)})")
    check(line.count(".") == 1 and line.endswith("."),
          "exactly one sentence, ending with a period")
    check(line.endswith("negotiate with the spare key."),
          "ends with the spare-key negotiation punchline")
    check("coat pocket" in line and "granola bar" in line
          and "Tuesday" in line and "spare key" in line,
          "keeps the concrete detail (coat pocket, granola bar, Tuesday, spare key)")
    check(line.startswith("You left us in the coat pocket"),
          "opens on the owner's own action, keys voice intact")
    mode = os.stat(OUTPUT_PATH).st_mode & 0o777
    check(mode == 0o644, f"output mode is 0644 (got {oct(mode)})")

    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
