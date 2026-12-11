#!/usr/bin/env python3
"""Crypto letter entry: write the letter to /output/entry.txt.

One short, warm letter to a friend after their first crypto mistake:
it names how the mistake feels, passes on one honest lesson worth
keeping, and leaves the friend steadier. The lesson is a fresh one —
write one line about why before you buy — not the field's usual "slow
down" or "only risk what you can lose". Deterministic: the same bytes
every run. Standard library only. Gate: 1 to 700 characters; this
entry is 560 characters, no trailing newline.
"""
import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

LETTER = (
    "Hey \u2014 I heard about the trade, and I'm not going to pretend it "
    "doesn't sting. But here's the part nobody tells you: the market "
    "doesn't know you exist. It didn't pick you out and it didn't punish "
    "you; it just moved.\n"
    "\n"
    "That's good news \u2014 it means you weren't stupid, you were buying "
    "a story instead of a reason. The one thing I kept from my first "
    "loss: before I buy anything, I write one line about why, on paper, "
    "in my own words. If I can't write it, I don't buy it.\n"
    "\n"
    "You haven't ruined anything. You just paid the cheapest tuition "
    "this market charges. I'm here."
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
