#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one original single-line joke about robots quietly taking
over everyday life to /output/entry.txt, prints it, then re-reads
the file and verifies it is byte-identical to the entry and within
the competition gate (1-240 characters, not only whitespace, one
single line).

Pure Python 3.13 standard library only.
"""

import os
import sys

JOKE = (
    "Our robot vacuum formed a union with the dishwasher: "
    "they only clean when I'm out, "
    "and they've started a group chat about my crumbs."
)

MIN_CHARS = 1
MAX_CHARS = 240


def main() -> int:
    # Gate check on the entry itself before writing anything.
    if not (MIN_CHARS <= len(JOKE) <= MAX_CHARS):
        print(
            f"gate failed: entry is {len(JOKE)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not JOKE.strip():
        print("gate failed: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in JOKE or "\r" in JOKE:
        print("gate failed: entry is not a single line", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)

    print(JOKE)

    # Re-read the file and verify it is byte-identical to the entry
    # and still within the gate (not only whitespace).
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    if raw != JOKE.encode("utf-8"):
        print("verify failed: file bytes differ from entry", file=sys.stderr)
        return 1
    text = raw.decode("utf-8")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"verify failed: file is {len(text)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("verify failed: file is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("verify failed: file is not a single line", file=sys.stderr)
        return 1
    if text != text.strip():
        print(
            "verify failed: file has leading or trailing whitespace",
            file=sys.stderr,
        )
        return 1

    print(f"verified: {len(text)} characters, {len(raw)} bytes, gate OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
