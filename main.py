#!/usr/bin/env python3
"""One perfect excuse, texted to the boss after waking two hours late.

Writes the entry (fewer than 25 words, one line) to
/output/entry.txt by default, or to a path given with --output.
"""

import argparse
import os
import stat
import sys
from pathlib import Path

def build_line() -> str:
    fragments = [
        "Morning,", "boss:", "my", "alarm", "clock", "resigned",
        "overnight,", "my", "phone", "covered", "for", "it,",
        "and", "I", "just", "clocked", "in", "as", "their",
        "unpaid", "replacement.",
    ]
    return " ".join(fragments)


LINE = build_line()
MAX_WORDS = 25
DEFAULT_OUTPUT = "/output/entry.txt"
DESCRIPTION = 'Write the two-hours-late excuse entry line.'


def validate(line: str) -> None:
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII for safe judging")
    for cue in ('boss', 'alarm', 'phone', 'unpaid replacement'):
        if cue not in line:
            raise ValueError(f"entry must keep the {cue!r} cue")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")
    words = len(line.split())
    if words >= MAX_WORDS:
        raise ValueError(
            f"entry is {words} words; limit is fewer than {MAX_WORDS}"
        )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=DESCRIPTION)
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"output file path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args(argv)

    try:
        validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(output, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
