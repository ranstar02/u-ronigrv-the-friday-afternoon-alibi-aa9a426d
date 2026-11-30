#!/usr/bin/env python3
"""The Friday Afternoon Alibi.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after breaking something on a Friday afternoon. Deterministic:
every run writes the exact same line.
"""

import os

LINE = (
    "I ran the cleanup script exactly as written. Unfortunately, "
    "'everything' included the production database. Rollback opens Monday."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry line must be 1-160 chars, got {len(LINE)}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
