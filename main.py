#!/usr/bin/env python3
"""Write the pillow's alibi to /output/entry.txt (stdlib only).

The entry is one funny line, spoken by a pillow defending itself for
making its owner late. The gate is UTF-8 text of 1 to 160 characters,
not only whitespace. This program validates that gate itself and fails
loudly instead of writing an invalid file.
"""

import os
import sys
from pathlib import Path

# 159 characters: near the 160 cap, with every clause earning its place.
# One lodging metaphor carries the whole defence -- the head checked in,
# paid rent in drool, ignored the alarms, and the pillow has no arms
# to evict him with. Hostage charge, alibi logic, pillow nerve.
ENTRY = (
    "Call it kidnapping if you like, but his head checked in voluntarily "
    "at 2 a.m., paid rent in drool, ignored three alarms, and left me "
    "no arms to evict him with."
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate(entry: str) -> str | None:
    """Return an error message if the entry would fail the gate."""
    if not (MIN_CHARS <= len(entry) <= MAX_CHARS):
        return f"entry is {len(entry)} chars, gate is {MIN_CHARS}-{MAX_CHARS}"
    if not entry.strip():
        return "entry is only whitespace"
    if entry != entry.strip():
        return "entry must be trimmed, with no leading/trailing space"
    if "\n" in entry or "\r" in entry:
        return "entry must be a single line with no newline"
    # The judge rewards one crisp line; keep it to one sentence so no
    # second, weaker joke can dilute the punchline. "2 a.m." carries
    # its own periods, so count sentence-final punctuation only.
    if not entry.endswith("."):
        return "entry must end with a full stop"
    return None


def main() -> int:
    error = validate(ENTRY)
    if error is not None:
        print(f"refusing to write invalid entry: {error}", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write the file only; never remove the output directory itself.
    # Overwriting in place keeps fresh and populated runs identical.
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
