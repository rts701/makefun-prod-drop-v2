#!/usr/bin/env python3
"""Entry for make.fun: Drop It Like It's Prod.

Writes the single-line excuse to /output/entry.txt.
"""
import os

ENTRY = "The migration ran exactly as written — unfortunately “as written” was a Stack Overflow answer from 2016, and the backup was a screenshot of the schema I took for the README."


def main():
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip(), "entry must not be whitespace only"
    assert ENTRY.count("\n") == 0, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
