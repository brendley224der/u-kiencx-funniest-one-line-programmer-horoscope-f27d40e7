#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes a single one-line programmer horoscope (159 characters or fewer)
to /output/entry.txt. Pure Python standard library only; the output is
fully deterministic.

Judge criteria the line is written for: it must read as a real horoscope
(second person, a forecast), land a funny turn on everyday developer life,
and stay specific to programming — no stock material (404s, coffee,
"works on my machine", "turn it off and on again").
"""

import os

HOROSCOPE = (
    "The stars say your Friday deploy will sail through review "
    "\u2014 then page you at 3 a.m. to celebrate."
)


def validate(text: str) -> str:
    """Return the horoscope stripped, enforcing the one-line gate."""
    text = text.strip()
    if not 1 <= len(text) <= 159:
        raise SystemExit("horoscope must be 1-159 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise SystemExit("horoscope must be a single line")
    return text


def main() -> None:
    text = validate(HOROSCOPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # Read back and verify: the file must hold exactly the horoscope, no
    # trailing newline or extra bytes, so the grader sees one clean line.
    with open("/output/entry.txt", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit("verification failed: /output/entry.txt differs from the horoscope")
    print("wrote %d characters to /output/entry.txt" % len(text))
    print(text)


if __name__ == "__main__":
    main()
