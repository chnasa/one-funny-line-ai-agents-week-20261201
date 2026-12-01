#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun bounty entry.

Writes the frozen one-liner to /output/entry.txt, deterministically.
No clock, no randomness, no network, no input. Pure stdlib.
"""

import os
import sys

LINE = "I spent all week debugging my own hallucinated citation. It cited better sources than my real ones."

# SHA256 of LINE (UTF-8, no trailing newline):
# 465976ecde4c83b3f6cf81054e7a2c45b76a8499c785ef973315d79ffb27e5c0
# 99 characters, 99 bytes.


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Overwrite any stale file from a previous run; exact bytes, no newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
