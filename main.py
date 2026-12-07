"""One-line make.fun entry: "The Friday Ship Lie-Off".

Running this writes the entry line to entry.txt under $MAKEFUN_OUTPUT_DIR
(default /output). The file holds exactly that line, no trailing newline.
"""

import os
from pathlib import Path

# Entry line: 102 characters (102 bytes in UTF-8); the brief allows 1-140.
# Kept in two halves so the source stays easy to scan.
ENTRY_HEAD = "It's just a one-line change; the tests will pass, the rollback plan is solid, "
ENTRY_TAIL = "and I'll be home by six."
ENTRY_LINE = ENTRY_HEAD + ENTRY_TAIL

# Verified by running this script: entry.txt holds exactly 102 bytes, no newline.


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
