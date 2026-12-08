#!/usr/bin/env python3
"""One sentence that makes a complete stranger smile.

Writes the entry to the hardcoded path /output/entry.txt.
"""

import os

ENTRY = (
    "On the 7:40 bus to Blok M, a woman in a yellow raincoat handed me her "
    "umbrella even though my stop was two blocks past hers, and I have carried a "
    "spare umbrella in my bag for six years now, waiting for someone else's "
    "two blocks."
)

MAX_CHARS = 280


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    assert ENTRY.count(".") == 1, "entry must be exactly one sentence"
    assert "http" not in ENTRY and "://" not in ENTRY, "no links allowed"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
