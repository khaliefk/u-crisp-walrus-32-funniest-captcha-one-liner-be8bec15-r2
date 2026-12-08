#!/usr/bin/env python3
"""Write the CAPTCHA one-liner entry to /output/entry.txt."""

import os

LINE = (
    "Thank you for clicking so precisely. Suspiciously precisely. "
    "Please redo the crosswalks more messily, like a human would."
)


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
