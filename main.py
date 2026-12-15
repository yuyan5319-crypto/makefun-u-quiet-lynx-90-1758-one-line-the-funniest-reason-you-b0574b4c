#!/usr/bin/env python3
"""Write the funniest one-line excuse for running late today."""
import os
import re

ENTRY = (
    "Sorry I'm late \u2014 my Roomba unionized overnight, barricaded the hallway "
    "with shoes, and demanded weekends off and a tiny hard hat."
)


def check(text):
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # Single-sentence check: count sentence-ending punctuation only when
    # followed by whitespace or end-of-string, so abbreviations/domains
    # inside the text are not miscounted as sentence breaks.
    sentences = len(re.findall(r"[.!?](?:\s|$)", text))
    if sentences != 1:
        raise ValueError(f"entry must be one sentence, counted {sentences}")
    if "\n" in text:
        raise ValueError("entry must be one line")
    # Gate requires UTF-8 text; ensure it encodes cleanly (output unchanged).
    text.encode("utf-8")


def main():
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("read-back mismatch")
    check(written)


if __name__ == "__main__":
    main()
