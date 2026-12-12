#!/usr/bin/env python3
"""Write a one-line Yelp review from a dog's point of view."""

import os

ENTRY = (
    "3/5 stars: she locks the bathroom door now like I didn't raise her, "
    "cries at dog videos while ignoring the original, then shares her "
    "fries one by one. Will return. I live here."
)


def validate_entry(entry):
    """Check the gate rules: 1-199 chars, one line, no double spaces."""
    if not 1 <= len(entry) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    return entry


def write_entry():
    entry = validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
