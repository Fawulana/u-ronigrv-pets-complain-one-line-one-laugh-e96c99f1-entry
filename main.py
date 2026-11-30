#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh -- make.fun entry.

Writes one line, in a dog's voice, airing a grievance about its human,
to /output/entry.txt. Deterministic: the same line on every run.
Python stdlib only, no network, no environment variables, no credentials.
"""

from pathlib import Path

LINE = (
    "He bought a doorbell camera so he can see who's at the door, "
    "and now my barking is 'redundant' \u2014 I was the doorbell."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The gate requires 1-140 characters; fail loudly instead of
    # shipping an invalid entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "line must be a single line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Exactly one line, no trailing newline: the file is the line.
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
