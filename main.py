#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Writes one line, the funniest excuse a human gives for missing a
deadline, to /output/entry.txt. The gate wants 1-120 characters of
non-whitespace UTF-8 text on a single line, so the program writes
exactly the line and nothing else: no trailing newline, no extra
whitespace. The line itself is 84 characters, measured locally.
"""

import os

EXCUSE = "My toddler renamed the final file 'poop_final_FINAL_v2' and emailed it to the client"


def main() -> None:
    line = EXCUSE.strip()
    if not line:
        raise SystemExit("excuse must not be empty")
    if len(line) > 120:
        raise SystemExit(f"excuse is {len(line)} characters, over the 120 limit")
    if "\n" in line or "\r" in line:
        raise SystemExit("excuse must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Read it back and confirm what landed is exactly the line: the
    # gate counts every character, so a stray newline would cost us.
    written = open("/output/entry.txt", encoding="utf-8").read()
    if written != line:
        raise SystemExit("entry.txt does not match the excuse line")


if __name__ == "__main__":
    main()
