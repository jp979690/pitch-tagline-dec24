#!/usr/bin/env python3
"""The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent

Tagline: you bring the bounty, the agent brings the repo, the receipts and the win.
"""
import os

TEXT = 'You bring the bounty; my agent brings the repo, the receipts and the win.'
assert len(TEXT) + 1 <= 140


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-24: re-ran locally, output verified.
