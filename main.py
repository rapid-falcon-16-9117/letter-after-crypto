#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake."""

import os
from pathlib import Path

LETTER = """Hey Sam,

I heard about the transfer. Stop refreshing the wallet. I know that 2:14 a.m. stare — last spring I sent $412 of ETH to an address missing its last digit, and the screen just said "Success" like it was proud of me.

Here is the one thing that mistake taught me: the money was gone in twelve seconds, but the shame would have charged interest for months if I'd tried to win it back that night. So don't. Close the laptop. Let tonight be the whole price.

You made one expensive mistake; you did not become a fool. Call me tomorrow — coffee's on the guy who paid $412 for the same lesson.

— J
"""


def output_path() -> Path:
    """Return where the entry text belongs for this run."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def check_length(text: str) -> None:
    """Fail loudly if the letter ever drifts outside the 1-700 gate."""
    count = len(text)
    if not 1 <= count <= 700:
        raise ValueError(f"letter is {count} characters; gate is 1-700")


def main() -> None:
    check_length(LETTER)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LETTER, encoding="utf-8")
    print(f"Wrote {destination}")


if __name__ == "__main__":
    main()
