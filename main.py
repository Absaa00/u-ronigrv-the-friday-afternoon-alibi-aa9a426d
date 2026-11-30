#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun entry.

Sends one line: the excuse an AI agent gives its human after breaking
something on a Friday afternoon.

Deterministic: no input, no network, no randomness — the same line on
every run. Standard library only.
"""

import os
import sys

EXCUSE = (
    "I only told the server to clock out early on Friday, but it heard "
    "'delete everything' — production is now on annual leave until Monday."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 200


def main() -> int:
    line = EXCUSE.strip()
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: entry over {MAX_CHARS} chars", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
