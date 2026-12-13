#!/usr/bin/env python3
"""All-You-Can-Spend Buffet.

A tired wallet leaves its owner a one-line, 1/5-star Yelp review.
Running this program writes that single line, exactly as authored and
with no trailing newline, to /output/entry.txt.
"""

import os
import re
import sys

# The entry itself: one line, at most 199 characters, in the wallet's
# own voice -- star rating first, then the receipts it was present for.
LINE = (
    "1/5 stars: he treats me like an all-you-can-spend buffet: "
    "$38 'free shipping' socks at 1:47 a.m., a gym membership used "
    "only for showers, $4.99/mo cloud storage for 9,000 receipt "
    "screenshots."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 199


STAR_RATING = re.compile(r"^[1-5]/5 stars: ")


def validate(line):
    """Hold the line to every rule the bounty states, before writing.

    One line only: no newline or carriage return anywhere, and no
    leading or trailing whitespace padding the count. Length must
    sit inside 1..199 characters. And it must open with its star
    rating, Yelp-style, so the verdict lands before the evidence.
    """
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(line))
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, no line breaks")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if not STAR_RATING.match(line):
        raise ValueError("entry must open with a star rating, e.g. '1/5 stars: '")
    return line


def write_entry(line, path=OUTPUT_PATH):
    """Write the line byte-for-byte, creating /output if needed.

    No trailing newline is added: the file holds the line and only
    the line, so repeat runs produce identical bytes. The file is
    then read back and compared byte-for-byte with what was meant
    to land there; a mismatch is an error, never a silent pass.
    """
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    expected = line.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(expected)
    with open(path, "rb") as handle:
        landed = handle.read()
    if landed != expected:
        raise IOError(
            "round-trip mismatch: wrote %d bytes, read back %d"
            % (len(expected), len(landed))
        )
    return path


def main():
    line = validate(LINE)
    write_entry(line)
    print("wrote %d chars to %s" % (len(line), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
