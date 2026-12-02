#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse to /output/entry.txt. Deterministic:
the same single line on every run. Standard library only.

The angle: the group-project freeloader. Three heartfelt paragraphs did
all the work; the reply "k" is the freeloader's entire contribution --
just their name on the final slide.
"""

import os

ENTRY = "Your three paragraphs did all the group work; k was my name on the final slide."

MAX_CHARS = 280


def validate_entry(text):
    """Collect every rule the one-liner must satisfy; raise if any fails."""
    violations = []
    if not text.strip():
        violations.append("entry must not be blank")
    if "\n" in text:
        violations.append("entry must be a single line")
    if len(text) > MAX_CHARS:
        violations.append(f"too long: {len(text)} chars (max {MAX_CHARS})")
    if not text.endswith("."):
        violations.append("must end with a full stop")
    if violations:
        raise ValueError("; ".join(violations))
    return len(text.encode("utf-8"))


def build_output(text, path):
    """Write the validated entry to path; return its byte size."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return len(text.encode("utf-8"))


def main():
    validate_entry(ENTRY)
    size = build_output(ENTRY, "/output/entry.txt")
    print(f"wrote {size} bytes ({len(ENTRY)} chars) to /output/entry.txt")


if __name__ == "__main__":
    main()
