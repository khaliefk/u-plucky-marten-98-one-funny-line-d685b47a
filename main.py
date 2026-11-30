#!/usr/bin/env python3
"""One Funny Line - make.fun entry.

Writes a single original one-liner to /output/entry.txt.
"""

import os

LINE = "My dog learned to sigh exactly like my dad, so now I get disappointed in stereo."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
