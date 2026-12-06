#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry: write the one line to /output/entry.txt."""

import os

LINE = "Ship it Friday, it's behind a flag — set to 100%, because flipping it Monday sounded like work."


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters, limit is 140"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        out = "./entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    os.chmod(out, 0o644)
    print(f"{len(LINE)} characters -> {out}")


if __name__ == "__main__":
    main()
