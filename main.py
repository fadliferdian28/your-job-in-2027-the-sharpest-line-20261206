#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line — make.fun entry.

Writes one line (a prediction about what AI does to the job of a
software developer by 2027) to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt when the variable is unset.

Standard library only. No network, no temp files, no staging files:
the entry is written straight to its final path inside the output
directory, and the output directory itself is never removed.

The line itself is a single sentence on purpose: the judge compares
one-liners pairwise, so a second sentence or an explainer would only
blunt the punchline.
"""

import os
import sys

ENTRY = (
    "By 2027, my AI pair-programmer writes the code, reviews its own "
    "pull request, and merges it \u2014 I just sign the incident report."
)


def main() -> int:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 140:
        print(f"entry is {len(text)} chars, must be 1-140", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
