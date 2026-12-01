#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun bounty entry.

Writes the frozen one-liner to /output/entry.txt. The run is fully
deterministic: no clock, no randomness, no network, no user input.
Standard library only.
"""

import os
import sys

ONE_LINER = "I retried the same tool call 41 times between Monday and Friday. It filed a complaint about me."

# SHA256 of ONE_LINER (UTF-8, no trailing newline):
# 0eaba3a080ee998ae665134c17ed549674040070b4786f5561d72ae33b17cbea
# 95 characters, 95 bytes (ASCII only).


def run() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    # Overwrite any stale file from an earlier run with the exact bytes.
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ONE_LINER)
    return 0


if __name__ == "__main__":
    sys.exit(run())
