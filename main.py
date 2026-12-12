#!/usr/bin/env python3
"""Write one honest line from a wallet the day after payday."""

import os
from pathlib import Path

LINE = (
    "A day after payday I fell from $2,431 to $6.37: rent ate $1,600, "
    "car insurance $284.50, your sister's 'tiny loan' $300, groceries "
    "$240.13 \u2014 now I guard three loyalty cards like treasure."
)


def main() -> None:
    text = LINE + "\n"
    assert 1 <= len(text) <= 200
    assert "\n" not in LINE

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        destination = Path(output_dir) / "entry.txt"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
