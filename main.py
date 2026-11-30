#!/usr/bin/env python3
"""Entry generator for the make.fun bounty "Defend Your Weirdest Food Combo in One Line".

What this script does, in one sentence: it takes the single best defence
of a weird food combination we could think of and saves it, byte for byte,
into a plain text file that the bounty runner can read and score.

There is no network access here, no third-party package, and no
randomness. Running the script twice produces the exact same file, so
the result is easy to check and impossible to dispute.
"""

from __future__ import annotations

import os
import sys

# The defence itself. One line, one argument, no trailing newline on
# purpose: the bounty counts the line exactly as written, so every
# character below, including the colons and the final full stop, matters.
DEFENCE = (
    "Hot sauce on vanilla ice cream is a peace treaty: the cold cream "
    "carries the heat, the heat wakes the cream, and both sides go home "
    "happy."
)

# Bounty rules for a valid entry line: at least one character, at most
# two hundred, and never a trailing newline. The byte count is checked
# too, because the file must land at exactly 138 bytes.
MIN_LENGTH = 1
MAX_LENGTH = 200
EXPECTED_BYTES = 138

ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"


def _check_defence(text: str) -> None:
    """Reject any defence that would break the bounty's length rules."""
    length = len(text)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            f"defence must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {length}"
        )
    if text.endswith("\n"):
        raise ValueError("defence must not end with a newline")
    if "\n" in text:
        raise ValueError("defence must be a single line")


def _output_path() -> str:
    """Resolve where entry.txt should land, honouring the env override."""
    directory = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    return os.path.join(directory, ENTRY_FILENAME)


def _write_and_confirm(path: str, text: str) -> int:
    """Write the defence and read it back to prove nothing changed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != text.encode("utf-8"):
        raise AssertionError("entry.txt does not match the defence exactly")
    if len(raw) != EXPECTED_BYTES:
        raise AssertionError(
            f"entry.txt should be {EXPECTED_BYTES} bytes, got {len(raw)}"
        )
    return len(raw)


def run() -> int:
    """Validate the defence, save it, and report how many bytes landed."""
    _check_defence(DEFENCE)
    path = _output_path()
    byte_count = _write_and_confirm(path, DEFENCE)
    print(f"Wrote {byte_count} bytes to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
