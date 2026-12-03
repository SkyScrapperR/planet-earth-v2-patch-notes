#!/usr/bin/env python3
"""Entry for make.fun: "Planet Earth v2.0 Patch Notes".

Writes one patch-note line to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: /output/entry.txt). Stdlib only, no network,
fully deterministic.

The line: a regression nobody asked for, in a straight
changelog voice — birdsong starting at 4 a.m. again, a fix
from v1.9 that did not hold. It recasts something true and
mildly annoying about the world (the dawn chorus waking you
up) as a software regression, with the deadpan closer
"Investigating." doing the comic work without ever breaking
the engineer's face.
"""

import os
import sys

LINE = (
    "Regression: birdsong now starts at 4 a.m. again. "
    "Fixed in v1.9; the fix did not hold. Investigating. No ETA."
)


def main() -> int:
    if not (1 <= len(LINE) <= 180):
        print(f"line length {len(LINE)} out of range 1-180", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
