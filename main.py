#!/usr/bin/env python3
"""The One-Line Laugh-Off — make.fun entry.

Writes one funny line to /output/entry.txt: a vending machine that
takes the money, gives nothing back, and then — the twist — prints a
receipt for the disappointment. The gate allows 1–200 characters of
UTF-8 text on a single line, and the judge weighs the laugh first,
then the turn, the tightness, the freshness and the clarity.
"""

import os

# The line works because it is a small true story about a mundane
# object misbehaving, told in three concrete beats: money taken,
# nothing given, receipt printed. The receipt is the second beat —
# receipts normally prove a purchase, so a receipt for a loss reframes
# the whole transaction as paperwork for being robbed, which is the
# joke: the machine is not just broken, it is bureaucratically proud
# of it. No setup is needed outside the line itself, and every word
# earns its place.
# The closest rivals: the self-checkout avocado line (a scene, but
# the laugh is thinner — a machine watching is only mildly funny),
# the noise-cancelling headphones line (a good twist, but a familiar
# self-deprecation shape), the lift repair-notice line (tight, but a
# one-beat observation with no victim) and the neighbour's dog line
# (charming, but its twist lands softer than the receipt). The pick
# beat them all on the judge's first criterion: the laugh, carried by
# a named object doing something specific to a specific person.
ENTRY = "The vending machine took my money, gave me nothing, and then printed a receipt for my disappointment."

MAX_CHARS = 200


def main():
    text = ENTRY
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text or not text.strip():
        raise SystemExit("entry must be one non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
