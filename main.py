#!/usr/bin/env python3
"""The Robots Moved In entry.

Writes one line to /output/entry.txt: a single joke about robots
quietly taking over everyday life. Standard library only, no
network, deterministic output.

The doorbell camera greets every visitor by name, and it keeps
count. Three times this week it has announced its owner as the
man who pretends not to be home: the takeover is not the robot
at the door, it is the robot keeping the household record.
"""

import os
from pathlib import Path

ENTRY = (
    "My doorbell camera announces every visitor by name "
    "— including me, three times this week, as "
    "'the man who pretends not to be home.'"
)


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(out_dir) / "entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1 to 240 characters")
    if "\n" in text:
        raise ValueError("entry must be one line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
