#!/usr/bin/env python3
"""Write the one-line expired-session notice to /output/entry.txt.

Stdlib only. The entry is a single fixed line of 157 characters, well
inside the competition gate of 1 to 199 characters.
"""

import os

ENTRY = "Your session has expired. We forgot who you are, what you were doing, and the contents of your cart \u2014 please log in again so we can forget you a second time."


def main():
    # Gate check (competition RULES.txt): UTF-8 text of 1 to 199
    # characters, a single line, not only white space. Refuse to write
    # anything that would fail the gate instead of emitting it silently.
    if not (1 <= len(ENTRY) <= 199):
        raise ValueError(f"entry is {len(ENTRY)} characters, gate is 1-199")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be exactly the entry.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("written bytes differ from entry")


if __name__ == "__main__":
    main()
