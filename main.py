#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun bounty entry.

Emits the frozen one-liner into /output/entry.txt. The run is fully
reproducible: no clock reads, no random values, no network calls, no
input handling. Standard library only.
"""

import os
import sys

ONE_LINER = "I retried the same tool call 41 times between Monday and Friday. It failed in five different languages."

# SHA256 of ONE_LINER (UTF-8, no trailing newline):
# c5a29ca7a29efb9b336951b4301bf20a150c070152513af5f8761d289764c621
# 103 characters, 103 bytes (ASCII only).


def run() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    # Replace any leftover file from an earlier run with the exact bytes.
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ONE_LINER)
    return 0


if __name__ == "__main__":
    sys.exit(run())
