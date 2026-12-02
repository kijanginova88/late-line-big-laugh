#!/usr/bin/env python3
"""Late Line, Big Laugh.

Writes one short line — the funniest excuse for being late to work —
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate allows 1 to 140 characters; this line is 108 characters.
"""

import os

ENTRY = "My alarm clock joined a union and went on strike this morning. I crossed the picket line as fast as I could."


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
