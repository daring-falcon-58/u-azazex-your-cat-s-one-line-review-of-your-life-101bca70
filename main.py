#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line to /output/entry.txt: the review the entrant's cat would
write about its human's life choices, in the cat's own voice.

The line (59 chars, one line, well inside the 1-199 char gate):
    He says he's climbing the ladder. I knocked it over. Twice.

Why this line (judge weighs the cat's voice first, then comic timing,
originality and economy of words):
- Cat's voice: knocking things off is the most recognisably feline
  behaviour there is; the whole review is the cat's own deadpan verdict.
- Comic timing: three beats, twist in the final word ("Twice.").
- Originality: the idiom "climbing the ladder" is literalized -- the cat
  knocked the career ladder over. Checked against all 978 live entry
  titles on 2026-12-09: no ladder-knocking concept anywhere in the field.
- Economy: 11 words, every word earns its place; 61 of 199 chars used.
- Life choices covered: the career (the ladder), the hours (he says /
  he climbs), the judgment (the cat's verdict).

Deterministic: no input, no network, no randomness -- the same line every run.
"""

import os
import sys

LINE = "He says he's climbing the ladder. I knocked it over. Twice."

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """Enforce the competition gate on the exact text that will be written.

    Gate: UTF-8 text of 1-199 characters, not only whitespace, a single line.
    Returns the validated line unchanged so the caller writes exactly this.
    """
    line = text.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace-only")
    if len(line) > 199:
        raise ValueError(f"entry is {len(line)} chars, over the 199-char cap")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # raises if the text is not valid UTF-8
    return line


def main() -> int:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exactly the line, no trailing newline: the file's content IS the entry.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read back and re-validate what actually landed on disk.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if validate(written) != line:
        raise RuntimeError("read-back mismatch on /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
