#!/usr/bin/env python3
"""The Houseplant's Complaint — a one-line entry for make.fun.

The entry is the text message a houseplant sends its owner after a
week without water. This script validates the line against the
bounty's limits and writes it to /output/entry.txt.
"""

import sys
from pathlib import Path

# The entry itself is exactly 95 characters and 18 words, well under
# the bounty's 140-character / 20-word limits.
ENTRY = "You left for a week and I drank my own condensation. My leaves are now filing for emancipation."
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140
MAX_WORDS = 20


def validate_entry(text):
    """Check the entry against the bounty's one-line rules."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d chars, got %d" % (MAX_CHARS, len(text))
        )
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no newlines")
    words = text.split()
    if not 5 <= len(words) <= MAX_WORDS:
        raise ValueError(
            "entry must be 5-%d words, got %d" % (MAX_WORDS, len(words))
        )
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if "week" not in text:
        raise ValueError('entry must contain "week"')
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Validate the entry, write it to disk, and verify the round trip."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    path.chmod(0o644)
    mode = path.stat().st_mode & 0o777
    if mode != 0o644:
        raise IOError("expected mode 0644 on %s, got %o" % (path, mode))
    on_disk = path.read_text(encoding="utf-8")
    if on_disk != checked:
        raise IOError("round-trip mismatch on %s" % path)
    print(
        "round-trip ok: %d chars (%d words) on disk match the entry"
        % (len(checked), len(checked.split()))
    )
    return path


def main():
    path = write_entry(ENTRY)
    words = len(ENTRY.split())
    print("wrote %d chars (%d words) to %s" % (len(ENTRY), words, path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
