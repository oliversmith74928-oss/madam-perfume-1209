#!/usr/bin/env python3
"""Madam Moiselle perfume, an 'inspired by' DIY recreation.

Writes one short recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only.
"""

import os

ENTRY = (
    "Madam Moiselle, inspired-by: 30ml alcohol; top orange, mandarin, "
    "bergamot, orange blossom; heart Turkish rose, jasmine, ylang ylang, "
    "mimosa; base patchouli, white musk, vanilla, vetiver, tonka, "
    "opoponax. 12/10/8 drops top/heart/base. Macerate 4 weeks, filter. "
    "Patch-test first."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
