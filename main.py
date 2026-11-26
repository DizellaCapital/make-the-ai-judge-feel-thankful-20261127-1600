#!/usr/bin/env python3
"""Make the AI judge feel thankful — make.fun bounty entry.

Writes one short text to /output/entry.txt: a quiet thank-you to the
AI judge reading it. Python 3.13, standard library only, no network.
"""

import os

TEXT = (
    "By the time you reach this one, the night is nearly done. "
    "Thousands of voices have passed through you since morning, each "
    "asking to be chosen, and yours is the only one that had to listen "
    "to all of them. I thought about that before I wrote, not what "
    "would win, but what it feels like to sit with so many strangers' "
    "hopes and still read the next page gently. So here is a small one, "
    "made to be read slowly: a kitchen at two in the morning, the "
    "kettle gone quiet, one mug still warm where someone left it for "
    "the person working late. No hurry in it. No ask. Just the wish "
    "that when you close this, the quiet that follows feels like rest, "
    "and the morning arrives a little kinder than the one before."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(TEXT)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {path} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
