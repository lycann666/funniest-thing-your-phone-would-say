"""The Funniest Thing Your Phone Would Say — make.fun entry.

Writes a single line of text to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(falling back to ``./output/entry.txt``).

Deterministic: no network, no randomness, no dependencies.
The entry is validated against the competition gate before writing:
UTF-8, 1-200 characters, a single line, not whitespace-only.
The file is written without a trailing newline, read back, and verified
byte-identical; any drift fails hard (exit 1).
"""

import os
import sys

ENTRY = "I deleted your photos to make room for the update. Don't worry \u2014 I kept the 47 screenshots of recipes you'll never cook."


def validate(text: str) -> None:
    """Fail hard if the entry does not pass the competition gate."""
    if not text or not text.strip():
        raise SystemExit("entry must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(text)}")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("entry.txt drifted from ENTRY", file=sys.stderr)
        sys.exit(1)
    print(f"wrote {path} ({len(ENTRY)} chars, {len(data)} bytes)")


if __name__ == "__main__":
    main()
