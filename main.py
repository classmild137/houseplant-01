#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You - make.fun entry.

Writes one line, 1-199 characters, to /output/entry.txt: the review
a houseplant would give its caretaker, in the plant's own voice.

The angle: the plant files a formal performance review on its human,
the way an employee reviews a manager. Setup (thrives on neglect),
two concrete charges (the apology-watering, the therapy talks), then
the rating lands the joke: 3/5, would grow here again - barely.
The em dash before the rating is the beat that lets the punchline
land; it is one character, so the line stays well inside the cap.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-199 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
"""

import os

LINE = (
    "Performance review: thrives on neglect, survives on vibes. "
    "Manager waters me like an apology and talks to me like a "
    "therapist. 3/5 — would grow here again, barely."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 199
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-199")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    # Read it back: the harness grades the file, so prove the bytes on
    # disk are exactly the line (guards against a partial write).
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the line")
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(LINE)


if __name__ == "__main__":
    main()
