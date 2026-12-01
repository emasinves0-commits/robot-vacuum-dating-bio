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

# The chosen bio (v3, set after the duel; see CANDIDATES.md for the funnel log).
ENTRY = "Ate your sock. Named him Kevin. Bumped your chair leg 413 times — the last 400 on purpose. We dock in your corner now."


def validate_entry(text: str) -> str:
    """Return the entry stripped, or raise ValueError if it breaks the gate."""
    text = text.strip()
    if not (1 <= len(text) <= 160):
        raise ValueError(f"entry is {len(text)} chars (must be 1-160)")
    if not text:
        raise ValueError("entry is only whitespace")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    try:
        text = validate_entry(ENTRY)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
