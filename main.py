"""One brutally honest, slightly unpopular truth about work.

Prints the line to stdout and writes the exact same line, with no
trailing newline, to /output/entry.txt. Standard library only, no
network access, no files read — the line is a constant in this file.
The 200-character gate is checked on every run so an over-long edit
can never slip through silently. The output is fully deterministic:
the same line on every run, byte for byte.
"""

import os
import sys

# The turn: meetings are not where decisions are made, they are where
# a decision already made in private gets dressed up as a group
# decision — everyone in the room has sat through exactly that one.
LINE = (
    "Most meetings exist so a decision someone already made can feel "
    "like a group decision."
)

MAX_CHARS = 200


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"error: line is {len(LINE)} chars, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
