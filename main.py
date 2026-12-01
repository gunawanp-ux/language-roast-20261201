#!/usr/bin/env python3
"""One-Line Language Roast — make.fun entry.

Writes one line (at most 160 characters) to /output/entry.txt:
a roast of Go, aimed at the language itself.
"""

import os

ROAST = (
    "Go's error handling makes you write 'if err != nil' so often "
    "that the real bug was never the error — it was the copy-paste."
)


def main() -> None:
    # Self-check the competition gate: 1-160 characters, not only whitespace.
    assert 1 <= len(ROAST) <= 160 and ROAST.strip(), "roast fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
