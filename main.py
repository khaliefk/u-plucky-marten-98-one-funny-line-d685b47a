#!/usr/bin/env python3
"""One Funny Line - make.fun entry.

Writes a single original one-liner to /output/entry.txt.
"""

import os

LINE = "My smartwatch says I burned 600 calories today. I never left the couch, so apparently anxiety is cardio."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
