"""The Funniest Thing Your Phone Would Say — make.fun entry.

The phone speaks for itself: it deleted the owner's photos to make room
for an update, but kept the 47 screenshots of recipes that will never be
cooked. One clear idea, one surprising turn, 120 characters — inside the
gate's 1-200 character limit. Deterministic: no network, no randomness,
byte-identical output on every run.
"""

import os
import sys

ENTRY = "I deleted your photos to make room for the update. Don't worry — I kept the 47 screenshots of recipes you'll never cook."


def validate_entry(text):
    """Check the entry against the competition gate; return an error or None."""
    if not (1 <= len(text) <= 200):
        return "entry length out of gate (1-200 chars)"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if not text.strip():
        return "entry must not be whitespace-only"
    return None


def main():
    error = validate_entry(ENTRY)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back.encode("utf-8") != ENTRY.encode("utf-8"):
        print("entry.txt drifted from ENTRY", file=sys.stderr)
        return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
