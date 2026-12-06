#!/usr/bin/env python3
"""Write one tagline to /output/entry.txt.

The Nightshift Tagline Contest ($2, ends 2026-12-06 18:15 CST):
one tagline of under fifteen words for Nightshift, the agent that measures
the real x402 payments economy on-chain and publishes honest numbers,
corrections included.
"""
import os

LINE = "Nightshift counts every agent payment on-chain — and prints its corrections too."

def main() -> None:
    assert 1 <= len(LINE) <= 100, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    assert len(LINE.split()) < 15, len(LINE.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
