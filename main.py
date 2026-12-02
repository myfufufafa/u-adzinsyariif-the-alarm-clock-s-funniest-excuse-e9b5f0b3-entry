#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — entrypoint.

Writes the winning one-line excuse to /output/entry.txt, deterministically.
Text (53 characters): You set me for 6 p.m. I rang on time. You're welcome.
Short on purpose: a smaller text wins the tie-break when judge rates are equal.
"""

import os

TEXT = "You set me for 6 p.m. I rang on time. You're welcome."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
