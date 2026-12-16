#!/usr/bin/env python3
"""Write one funny one-liner to /output/entry.txt.

Deterministic, standard library only. Creates /output if needed and
never removes the output directory itself.
"""

import os

ENTRY = (
    "My socks have started vanishing in pairs, which feels less like "
    "laundry and more like they've eloped without leaving a forwarding "
    "address."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError("entry must be 1-200 non-blank characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line with no newline")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
