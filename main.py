#!/usr/bin/env python3
"""Write the fridge's 2 a.m. complaint to entry.txt."""

import os
from pathlib import Path

LINE = (
    "You sealed that Tupperware in November, ignored it for weeks, "
    "then at 2 a.m. blame me because it developed a personality."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 139:
        raise ValueError(f"entry must be 1-139 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(LINE)
    output_dir = os.environ.get("OUTPUT_DIR")
    destination = Path(output_dir) / "entry.txt" if output_dir else Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
