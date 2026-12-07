#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes a tight Bitcoin outlook (1-800 chars) ending with a concrete
Christmas Day 2026 price prediction to /output/entry.txt.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December, up 7-9% from a low "
    "of $40,953. The 6 December close was $47,201: $58,935 on 2 December, a "
    "flush to $52,000 on 3 December, then $45,500 on 4 December. Thirty days: "
    "-38.8%. Year to date: -46.9%. This bounce is short-covering after forced "
    "selling cleared, not new buying. The Reuters-reported fear that AI could "
    "break Bitcoin's encryption is unresolved, so ETF flows stay cautious and "
    "thin holiday liquidity cuts both ways. The rally stalls under $50,000 "
    "resistance: no retest of the low, no reclaim of $55,000 before Christmas. "
    "Christmas Day call: $48,500, range $44,000-$52,000, confidence 55%. "
    "Wrong if: a daily close below $43,000 breaks the bounce and points to "
    "$41,000; a close above $52,000 means the crash is fully retraced and this "
    "call is too low."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"entry.txt: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
