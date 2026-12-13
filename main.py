#!/usr/bin/env python3
"""Write one wallet Yelp-review line to /output/entry.txt."""

import os

LINE = (
    "1/5 stars: he treats me like an all-you-can-spend buffet: "
    "$38 'free shipping' socks at 1:47 a.m., a gym membership used "
    "only for showers, $4.99/mo cloud storage for 9,000 receipt screenshots."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(LINE)}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
