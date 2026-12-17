#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "Grandma's Funniest One-Liner"
($2, https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e), by @piratedyan-02.
Deterministic: the same bytes are written on every run.
"""
import os
from pathlib import Path

TEXT = "Love, I typed 'lol' so the phone wouldn't know I was laughing — also, have you eaten? Call me. — Grandma"

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
