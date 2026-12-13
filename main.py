#!/usr/bin/env python3
"""Write a single deadpan excuse for being late.

The program is intentionally deterministic: every run produces exactly the
same one-line UTF-8 entry, with no randomness, clock, network, or input.
"""

import os
import sys


OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The excuse stays short enough for the punchline to land immediately:
# an ordinary act of politeness becomes an obligation nobody can escape.
ENTRY = (
    "Sorry I'm late — I held a door for a stranger carrying nothing, "
    "and he insisted on returning the favor for six blocks."
)

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate_entry(text: str) -> str:
    """Return the entry unchanged, or raise if it breaks the one-line rules."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")

    if "\n" in text or "\r" in text:
        raise ValueError("entry must contain exactly one line")

    if not text.strip():
        raise ValueError("entry must not be only whitespace")

    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )

    # Encoding here catches any character that could not be written as UTF-8
    # before the output file is touched.
    text.encode("utf-8")
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated entry as one UTF-8 line ending in a newline."""
    line = validate_entry(text)

    output_dir = os.path.dirname(path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())

    # Only the file we created is chmodded; never the output directory.
    os.chmod(path, 0o644)


def main() -> int:
    try:
        write_entry(ENTRY)
    except (OSError, TypeError, ValueError) as error:
        print(f"failed to write entry: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
