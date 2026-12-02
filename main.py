#!/usr/bin/env python3
"""Write the competition artifact: one pitch line, ice sold to a penguin.

The line lives in entry.txt beside this script. It is written byte for byte
identically on every run to $MAKEFUN_OUTPUT_DIR/entry.txt, or
/output/entry.txt when that variable is unset.

The gate wants UTF-8 text of 1 to 199 characters that is not only white
space, so the checks below mirror it and fail loudly rather than shipping an
artifact that would score zero.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"
MAX_CHARS = 199


def pitch() -> str:
    """The single pitch line, stripped of trailing newline and whitespace."""
    return SOURCE.read_text(encoding="utf-8").strip()


def main() -> int:
    line = pitch()

    if not line or line.isspace():
        print("entry is empty or only white space", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"entry is {len(line)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1
    if any(ch.isspace() and ch != " " for ch in line):
        print("entry must be one line of plain spaces", file=sys.stderr)
        return 1

    payload = line.encode("utf-8")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(payload)

    print(f"wrote {len(line)} chars / {len(payload)} bytes to {out_dir / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
