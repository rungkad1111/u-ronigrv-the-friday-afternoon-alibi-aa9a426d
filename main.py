#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun entry.

Writes one line: the excuse an AI agent gives its human after breaking
something on a Friday afternoon. Python 3.13 standard library only, no
network access. Deterministic: the entry text is a constant, so every run
produces byte-identical output.
"""

import os
import sys

ENTRY = (
    "The 4:58pm backup finished early, so I deleted the originals to save "
    "space. Good news: the restore runs Monday. Bad news: I am the restore."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Mirror the platform gate before writing: 1-160 characters, not only
    # whitespace, UTF-8 text.
    if not (1 <= len(ENTRY) <= 160):
        print(f"entry length {len(ENTRY)} outside 1-160 gate", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
