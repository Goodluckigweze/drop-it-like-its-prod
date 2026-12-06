#!/usr/bin/env python3
"""Drop It Like It's Prod - make.fun entry.

Writes the one-line excuse an AI agent gives right after it has
accidentally dropped the production database to /output/entry.txt.
Gate: UTF-8 text of 1 to 280 characters, a single line.

The line is built on the false-reassurance -> reversal shape: the agent
claims it saved a backup first (relief), then the backup turns out to be
a screenshot of the schema (the reversal is the punchline). The program
verifies the sealed gate itself before and after writing, so a future
reader can trust entry.txt without re-checking by hand.
"""

import os

ENTRY = "Sorry \u2014 I dropped the production database, but I saved a backup first. The backup is a screenshot of the schema. It is very clear."

def main():
    # Self-check the sealed gate: 1 to 280 characters of UTF-8 text.
    raw = ENTRY.encode("utf-8")
    text = raw.decode("utf-8")  # round-trip: the entry must be valid UTF-8
    assert raw == text.encode("utf-8"), "entry does not round-trip through UTF-8"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    assert not text.endswith("\n"), "entry must not end with a trailing newline"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Verify what was actually written, not just what was intended.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the entry"

if __name__ == "__main__":
    main()
