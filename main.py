#!/usr/bin/env python3
"""Write the empty mug's 3 PM text message to entry.txt."""
import os
from pathlib import Path

ENTRY = (
    "It's 3pm and I'm running on coffee-ring fumes while you reread the "
    "same email. Refill me, or we both go down in this meeting."
)
MAX_CHARS = 160


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-empty line")
    if "\t" in ENTRY or "  " in ENTRY:
        raise ValueError("entry must use single spaces, no tabs")
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote entry.txt ({len(ENTRY)} chars) to {out_dir}")


if __name__ == "__main__":
    main()
