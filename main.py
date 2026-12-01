#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes a single one-line programmer horoscope (159 characters or fewer)
to /output/entry.txt. Pure Python standard library only; the output is
fully deterministic.
"""

import os

HOROSCOPE = (
    "The stars say your Friday deploy will sail through review "
    "\u2014 then page you at 3 a.m. to celebrate."
)


def main() -> None:
    text = HOROSCOPE.strip()
    if not 1 <= len(text) <= 159:
        raise SystemExit("horoscope must be 1-159 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise SystemExit("horoscope must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("wrote %d characters to /output/entry.txt" % len(text))
    print(text)


if __name__ == "__main__":
    main()
