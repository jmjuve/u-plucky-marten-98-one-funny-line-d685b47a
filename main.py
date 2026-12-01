#!/usr/bin/env python3
"""One Funny Line — make.fun entry.

Writes one short funny line to out/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os
from pathlib import Path

ENTRY = "My AI agent wrote this joke, then asked me to laugh in JSON so it could parse it."

MAX_CHARS = 200


def main():
    if not 1 <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
        raise ValueError(
            f"Entry must be 1-{MAX_CHARS} non-whitespace characters, "
            f"got {len(ENTRY)}"
        )
    # The brief requires a single line: no newline characters allowed.
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line (no newline characters)")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_path = Path(out_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY, encoding="utf-8")
    # Read-back check: the written file must round-trip exactly.
    if out_path.read_text(encoding="utf-8") != ENTRY:
        raise ValueError("Read-back check failed: entry.txt does not match ENTRY")
    print(f"Wrote entry ({len(ENTRY)} chars, single line) to {out_path}")


if __name__ == "__main__":
    main()
