#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You.

Writes the final one-sentence apology to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it to stdout.

Standard library only. Deterministic: the same bytes on every run.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY = (
    "I'm sorry I cited a study that doesn't exist and then defended it "
    "with the confidence of a man lying about his golf score."
)

EXPECTED_SHA256 = (
    "364677ddb98ce54a7c88a8b1b6a8d026bb30f13b4e776fe76fae62b670c67e14"
)


def output_path() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def check() -> int:
    """Re-read entry.txt and verify sha256, length, one line, one sentence."""
    path = output_path()
    try:
        raw = path.read_bytes()
    except FileNotFoundError:
        print(f"FAIL: {path} does not exist (run without --check first)")
        return 1
    text = raw.decode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()
    problems = []
    if digest != EXPECTED_SHA256:
        problems.append(f"sha256 mismatch: got {digest}")
    if not 1 <= len(text) <= 200:
        problems.append(f"length {len(text)} chars, outside 1-200")
    if text.strip() == "":
        problems.append("entry is only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry is not a single line")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("entry is not exactly one sentence ending in '.'")
    if text != ENTRY:
        problems.append("entry text differs from ENTRY in main.py")
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}")
        return 1
    print(
        f"OK: entry.txt valid — {len(text)} chars, 1 line, 1 sentence, "
        f"sha256 {digest}"
    )
    return 0


def main(argv) -> int:
    if argv and argv[0] == "--check":
        return check()
    path = output_path()
    # No trailing newline: the file is exactly the one sentence.
    path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
