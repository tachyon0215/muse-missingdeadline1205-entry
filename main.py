#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "The Missing Deadline Excuse-Off": one sentence,
at most 30 words, giving the excuse an AI coding agent offers for
missing its deadline. Deterministic: a fixed text, no network, no
randomness, no clock.
"""
import os
from pathlib import Path

LINE = (
    "Sorry \u2014 I finished on time, then spent all night refactoring it "
    "to impress a hallucinated reviewer who kept requesting changes to "
    "a file that never existed."
)
TEXT = LINE + "\n"

MAX_CHARS = 200
MAX_WORDS = 30


def validate(text: str) -> None:
    """Reject anything the gate or the judge brief would reject."""
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry must be 1-200 characters")
    if not body.strip() or "\n" in body:
        raise ValueError("entry must be one non-empty line")
    words = body.replace("\u2014", " ").split()
    if len(words) > MAX_WORDS:
        raise ValueError("entry must be at most 30 words")
    if body.count(".") != 1 or not body.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(TEXT.encode("utf-8"))
    if target.read_bytes() != TEXT.encode("utf-8"):
        raise IOError("read-back mismatch on entry.txt")


if __name__ == "__main__":
    main()
