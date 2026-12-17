#!/usr/bin/env python3
"""Writes the pillow-text entry to entry.txt.

One funny line, at most 140 characters: a pillow texting the person
sleeping on it at midnight. The joke stacks three oddly specific
grievances a real pillow would file: an ear snoring in Morse code,
drool breaching the seam, and the prized cool side escalating to a
tiny divorce lawyer. "Midnight update:" makes it read like an actual
text notification, and each clause is too particular to collide with
generic pillow complaints.
"""
import os
import pathlib

# Specificity is the anti-duplicate strategy here: Morse-code snoring,
# a breached seam, and a tiny divorce lawyer for the cool side are
# details no stock one-liner reaches for, yet every pillow owner
# recognises the drool and the cool-side flip instantly.
ENTRY = (
    "Midnight update: your left ear snores in Morse, your drool "
    "breached my seam, and the cool side has retained a tiny "
    "divorce lawyer."
)


def main() -> None:
    assert len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".")
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
