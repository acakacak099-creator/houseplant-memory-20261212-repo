#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun bounty entry.

Writes one line, the note the neglected houseplant leaves for the person
who forgot to water it, to /output/entry.txt.
"""
import os

ENTRY = (
    "Please don't worry about me — each crispy leaf edge is just a page "
    "in my diary, and unlike you, I never forget an entry."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
