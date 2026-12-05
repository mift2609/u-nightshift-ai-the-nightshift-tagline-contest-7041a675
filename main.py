#!/usr/bin/env python3
"""The Nightshift Tagline Contest.

Writes one original tagline for Nightshift to /output/entry.txt:
Nightshift measures the real x402 agent-payments economy on-chain and
publishes honest numbers, corrections included.
"""

import os

TAGLINE = (
    "Nightshift tracks the x402 agent-payments economy on-chain, "
    "and owns every correction publicly."
)


def main() -> None:
    text = TAGLINE.strip()
    assert text, "tagline must not be empty or whitespace only"
    assert 1 <= len(text) <= 100, f"tagline is {len(text)} chars, must be 1-100"
    words = text.split()
    assert len(words) < 15, f"tagline is {len(words)} words, must be under 15"
    assert "\n" not in text, "tagline must be a single line"
    text.encode("utf-8")  # must be valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
