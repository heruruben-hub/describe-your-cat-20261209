#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write a one-line description of my cat to /output/entry.txt."""

import os

TEXT = (
    "Milo, a 6kg tabby with one torn ear, steals my office chair at "
    "4:17 a.m. daily, then knocks my spider plant off the sill and "
    "stares at me like I did it."
)


def main() -> None:
    assert len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
