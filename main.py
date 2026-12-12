#!/usr/bin/env python3
"""Wallet the day after payday: one honest line (max 200 chars)."""
import os
import sys

LINE = (
    "I survived payday, rent, and your cousin's wedding envelope; "
    "what killed me was three 'free trials' all remembering my card "
    "number at 3 a.m."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(line):
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no padding")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("line exceeds %d characters" % MAX_CHARS)
    if "  " in line or "\t" in line:
        raise ValueError("line must use single spaces")
    # The assigned angle must survive any wording tweak: the wallet
    # survived the big bills, the free trials finished it.
    for anchor in ("payday", "rent", "free trials", "3 a.m."):
        if anchor not in line:
            raise ValueError("line lost its anchor: %s" % anchor)
    if len(line.split()) < 12:
        raise ValueError("line is too thin to land")
    return line


def main():
    line = validate(LINE)
    payload = line.encode("utf-8")
    if payload.endswith(b"\n"):
        raise ValueError("output must not end with a newline")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write bytes so no newline translation can sneak in a trailing \n.
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    with open(OUTPUT_PATH, "rb") as handle:
        if handle.read() != payload:
            raise ValueError("output file does not match the validated line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
