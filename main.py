#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

One line, the funniest excuse for replying "k" to a three-paragraph
message: the reply was read twice, a heartfelt answer was drafted in
the head, and then the thumb filed the whole thing under "k" and sent
it before an appeal could be lodged. Specific (three paragraphs read
twice, the thumb, the filing), vivid (a heartfelt reply drafted in
the head, then filed away), and it lands on the punchline: "k".
Pure Python stdlib: main.py writes the line to /output/entry.txt
(1-280 characters, one line) and reads it back to confirm what landed.
"""

import os

ENTRY = "I read all three paragraphs twice, drafted a heartfelt reply in my head, and then my thumb filed the whole thing under 'k' and hit send before I could appeal."


def main():
    line = ENTRY
    if not 1 <= len(line) <= 280:
        raise SystemExit("entry line must be 1-280 characters")
    if not line.strip():
        raise SystemExit("entry line must not be only whitespace")
    if line != line.strip():
        raise SystemExit("entry line must not have leading or trailing whitespace")
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in line):
        raise SystemExit("entry line must not hold control characters")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    if "  " in line:
        raise SystemExit("entry must not hold double spaces")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # Read it back: the gate reads this exact file, so confirm what landed.
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    if content != line + "\n":
        raise SystemExit("entry.txt does not match the entry line")
    if content.count("\n") != 1:
        raise SystemExit("entry.txt must hold exactly one line")


if __name__ == "__main__":
    main()
