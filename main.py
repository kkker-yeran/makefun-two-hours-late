#!/usr/bin/env python3
"""Generate a short, funny late-to-work text for the boss."""

import argparse
import os
from pathlib import Path

FRAGMENTS = [
    "Boss,",
    "my",
    "alarm",
    "clock",
    "unionized,",
    "demanded",
    "weekends,",
    "and",
    "negotiated",
    "a",
    "two-hour",
    "nap;",
    "I",
    "am",
    "racing",
    "in",
    "now,",
    "coffee",
    "bribe",
    "included,",
    "deeply",
    "sorry.",
]


def build_line() -> str:
    return " ".join(FRAGMENTS)


def validate(line: str) -> None:
    if not line or line != line.strip() or "  " in line:
        raise ValueError("line must have no stray whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.isascii():
        raise ValueError("line must be plain ASCII")
    if len(line.split()) >= 25:
        raise ValueError("line must be fewer than 25 words")
    if not line.endswith("."):
        raise ValueError("line must end with a period")
    if "two-hour" not in line or "sorry" not in line:
        raise ValueError("line must mention the delay and apologize")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="where to write the entry (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    line = build_line()
    validate(line)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line + "\n", encoding="ascii")
    os.chmod(output_path, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
