#!/usr/bin/env python3
"""Wallet horoscope for next week: one line, at most 20 words.

Writes exactly one horoscope line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it). Stdlib only,
deterministic, no network, no clock, no randomness. No trailing newline.
"""

import os

LINE = "Saturn squares your seed phrase: expect one glorious pump, three rugged mornings, and gas money borrowed from tomorrow."

WORDS = LINE.split()
assert 1 <= len(WORDS) <= 20, "line must be at most 20 words"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Verify what landed: exactly the line, nothing more, nothing less.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "entry.txt must hold exactly the horoscope line"
    assert 1 <= len(written.split()) <= 20, "line must be at most 20 words"


if __name__ == "__main__":
    main()
