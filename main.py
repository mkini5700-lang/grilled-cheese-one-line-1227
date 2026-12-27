#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Emit one line: a complete recipe for the perfect grilled cheese.

Half-inch sourdough, mayo on the outsides dusted with Parmesan so the
crust itself turns into lacy cheese, exact weights of grated sharp
cheddar and mozzarella filled edge to edge, low heat, 3-4 minutes a
side, judged by colour. The line won a 10-variant blind tournament
(see TOURNAMENT.md) and was revised once to add the cheese weights.

Output goes to entry.txt inside $MAKEFUN_OUTPUT_DIR, falling back to
$OUTPUT_DIR, then /output. The line is also printed to stdout.
Standard library only.
"""

import os
import re
import sys
from pathlib import Path

ENTRY = (
    "Mayo both outsides of two half-inch sourdough slices, dust with "
    "Parmesan, fill edge to edge with 40g grated sharp cheddar and "
    "30g mozzarella, and cook low, 3-4 minutes a side, until deep gold."
)

MAX_CHARS = 200
FORBIDDEN = re.compile(r"https?://|www\.|@\w", re.IGNORECASE)


def validate(line: str) -> None:
    """Raise ValueError unless line is a legal one-line entry."""
    if line != line.strip() or not line:
        raise ValueError("entry must be non-empty with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if FORBIDDEN.search(line):
        raise ValueError("entry must not contain links or handles")


def resolve_output_dir(env: dict) -> Path:
    """MAKEFUN_OUTPUT_DIR wins, then OUTPUT_DIR, then /output."""
    for key in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = env.get(key, "").strip()
        if chosen:
            return Path(chosen).expanduser()
    return Path("/output")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1

    destination = resolve_output_dir(os.environ)
    destination.mkdir(parents=True, exist_ok=True)
    output_file = destination / "entry.txt"
    output_file.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output_file, 0o644)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
