#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes one line of last words from a phone at 1% battery to
/output/entry.txt (or $OUTPUT_DIR/entry.txt for local testing).
"""

import os
from pathlib import Path

LINE = (
    "One percent left, so here's the truth: I know your passcode, "
    "your 3 a.m. searches, and that you never read the terms. "
    "I take it all with me."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars"
    assert "\n" not in text, "entry must be a single line"
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
