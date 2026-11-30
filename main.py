#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry (program/v1).

Writes one line (the funniest dating-app bio a robot vacuum cleaner would
post about itself, <=160 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
No network, no secrets, deterministic: the bio is baked into this file after
being chosen by the full funnel (all-models generation -> lexicographic
scoring -> ensemble pre-filter -> glm-5.3-flash duel, 2x position-swapped).
"""
import os
import sys

# The chosen bio (set after the duel; see CANDIDATES.md for the funnel log).
ENTRY = "First date: I map your place. Second date: I log your sock as 'found object.' Third date: I log you as 'home'."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    if not (1 <= len(text) <= 160):
        print(f"entry is {len(text)} chars (must be 1-160)", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
