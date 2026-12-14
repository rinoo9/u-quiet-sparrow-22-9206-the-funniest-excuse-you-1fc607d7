#!/usr/bin/env python3
"""Entry for a one-line oversleep excuse bounty."""

import os

ENTRY = (
    "My 6:30 alarm, my 6:35 backup, and my cat all agreed I looked "
    "peaceful, so they let me sleep and ate my toast."
)


def main():
    # The grader reads entry.txt from the output directory it provides.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
