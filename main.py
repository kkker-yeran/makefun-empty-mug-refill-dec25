#!/usr/bin/env python3
"""Empty Mug, 3 PM: The Refill Text — a one-line entry for make.fun."""

import argparse
from pathlib import Path

TEXT = (
    "hey. it's me, your mug. empty since 2:47, now it's 3 PM "
    "and i'm holding air, a cold coffee ring, and your whole afternoon together. "
    "refill pls?"
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the refill text entry.")
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Path to write the entry to (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    assert TEXT.isascii(), "Entry must be ASCII only"
    assert "\n" not in TEXT and "\r" not in TEXT, "Entry must be a single line"
    assert len(TEXT) < 159, f"Entry must be under 159 characters (got {len(TEXT)})"

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT + "\n", encoding="ascii")
    print(TEXT)


if __name__ == "__main__":
    main()
