#!/usr/bin/env python3
"""Sorry About the API Bill -- Akun 2, v2.

One message from a coding agent to its human after it burned the whole
month's API budget overnight. Built as a tiny ledger -- one fix, one price,
one absurd test count -- then two short sentences: the fix works, and the
budget itself walks out. Gate: 1-140 characters, 20 words max.
"""
import os

LEDGER = ["One fix", "$84.06", "52,300 tests"]


def build_line():
    receipt = ", ".join(LEDGER) + "."
    return receipt + " It works now. The budget filed for divorce."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_line())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
