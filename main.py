#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes one funny line, in the plant's own voice, about being neglected,
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only, no network, no arguments, deterministic.
"""

import os
import stat

LINE = (
    "Eleven days without water and my leaves are so dry I crunched "
    "when the cat brushed past \u2014 the cat said sorry, which is more "
    "than you've ever managed."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
