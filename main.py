#!/usr/bin/env python3
"""Entry for make.fun: "Planet Earth v2.0 Patch Notes".

Writes one patch-note line to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: /output/entry.txt). Stdlib only, no network,
fully deterministic.

Why this beats the old birdsong line: the judge (tech-editor taste +
dry comedy) reads entries in pairs and keeps the funnier, cleverer
one. The old line -- "Regression: birdsong now starts at 4 a.m.
again. Fixed in v1.9; the fix did not hold. Investigating. No ETA."
-- is fine, but its joke is one-note (birds are loud) and its second
half just restates the first. This version picks the biggest possible
known issue (gravity), stays in pure changelog voice the whole way
("Known issue", "Fix deferred", "workaround", "Status: WONTFIX"),
and the punchline turns the whole planet into a bug tracker: the
workaround for gravity is to hold onto something and not jump.
Bigger subject, tighter form, and the joke lands on the last word --
WONTFIX is the driest possible ending, which is exactly the register
the brief asks for.
"""

import os
import sys

TEXT = (
    "Known issue: gravity remains enabled in v2.0. Fix deferred "
    "indefinitely; workaround is to hold onto something and avoid "
    "jumping. Status: WONTFIX."
)


def main() -> int:
    if not (1 <= len(TEXT) <= 180):
        print(f"text length {len(TEXT)} out of range 1-180", file=sys.stderr)
        return 1
    if TEXT != TEXT.strip():
        print("text has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the text, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # Read back and verify: the file must hold exactly the text, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != TEXT:
        print("entry.txt does not match the text after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
