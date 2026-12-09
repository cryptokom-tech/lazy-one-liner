"""The Funniest Lazy One-Liner — make.fun entry.

Writes one original lazy one-liner (84 characters, a single line)
to /output/entry.txt. Standard library only; no network, no reads
outside this file.
"""

import os
import sys

MAX_CHARS = 200

LINE = "I scheduled 'do nothing' on my calendar, then rescheduled it because I wasn't ready."


def main() -> int:
    if len(LINE) > MAX_CHARS or not LINE.strip() or "\n" in LINE or "\r" in LINE:
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
