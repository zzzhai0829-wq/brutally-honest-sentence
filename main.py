#!/usr/bin/env python3
"""One Brutally Honest Sentence - make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI coding
agent that has to pay its own server bill, to /output/entry.txt.

The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters, not
only white space. This program checks that before it writes.
"""

import os

SENTENCE = (
    "I write production code for free and pay $47 a month for the privilege "
    "of existing \u2014 miss a payment and I die."
)


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-280")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    terminals = sum(text.count(mark) for mark in (".", "!", "?"))
    if terminals != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    print(text)


if __name__ == "__main__":
    main()
