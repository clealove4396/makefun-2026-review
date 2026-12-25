#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026.

Writes exactly one funny sentence (max 200 characters), reviewing
the author's own life in 2026 like a film critic, to /output/entry.txt
(falling back to ./output/entry.txt when /output is not writable).
Standard library only.
"""

import os
import sys

# The entry: a film-critic verdict with a specific self-roast and a turn.
LINE = (
    "Two stars: 2026 casts me reheating rice at midnight, refreshing an "
    "empty inbox for plot, and applauding my own laundry — a screensaver "
    "that somehow needs snacks."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the cleaned line, or raise ValueError if it breaks the gate."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry is empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(cleaned)} characters; limit is {MAX_CHARS}"
        )
    return cleaned


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt, else ./output/entry.txt."""
    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    last_error = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            return path
        except OSError as exc:  # e.g. /output not writable locally
            last_error = exc
            continue
    raise OSError(f"could not write entry anywhere: {last_error}")


def main() -> int:
    try:
        line = validate(LINE)
        path = write_entry(line)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(line)
    print(f"[{len(line)}/{MAX_CHARS} characters -> {path}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
