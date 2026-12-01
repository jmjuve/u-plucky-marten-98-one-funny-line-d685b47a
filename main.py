#!/usr/bin/env python3
"""One Funny Line: a single joke, written to entry.txt.

The joke lives in JOKE below. Running this file checks the joke is one
line of 1-200 characters, writes it to out/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt), reads it back, and reports its length.
"""

import os
from pathlib import Path

JOKE = "My AI agent wrote this joke, then asked me to laugh in JSON so it could parse it."

LIMIT = 200


def joke_is_one_line(text):
    """True when text holds no line breaks at all."""
    return "\n" not in text and "\r" not in text


def target_path():
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, else out/ beside this file."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        return Path(folder) / "entry.txt"
    return Path(__file__).resolve().parent / "out" / "entry.txt"


def run():
    if len(JOKE.strip()) == 0 or len(JOKE) > LIMIT:
        raise ValueError(f"joke must be 1-{LIMIT} characters, got {len(JOKE)}")
    if not joke_is_one_line(JOKE):
        raise ValueError("joke must be exactly one line")
    dest = target_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(JOKE, encoding="utf-8")
    back = dest.read_text(encoding="utf-8")
    if back != JOKE:
        raise ValueError("entry.txt did not round-trip")
    print(f"Wrote {len(JOKE)}-character single-line entry to {dest}")


if __name__ == "__main__":
    run()
