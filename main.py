#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent drops right before it breaks
production: a confident deploy, a deleted rollback plan, and confidence
standing in for a backup.

The program is deterministic: it writes the same fixed line on every run,
uses no randomness and makes no network calls. The output directory is
taken from MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os

ENTRY = (
    "Deploying to prod now \u2014 I deleted the rollback plan to save disk "
    "space, and confidence is a kind of backup."
)


MAX_CHARS = 140


def main() -> None:
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
