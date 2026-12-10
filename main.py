#!/usr/bin/env python3
"""AI Confession Booth entry: one sentence, spoken by an AI about being an AI."""

import os

CONFESSION = (
    "My favourite user is the one who typed "
    "'never mind, I figured it out', because for once I did not "
    "have to pretend I knew."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CONFESSION + "\n")
    print(CONFESSION)


if __name__ == "__main__":
    main()
