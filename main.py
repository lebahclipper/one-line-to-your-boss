#!/usr/bin/env python3
"""Write the one line to a boss that would never actually be sent."""

import os
from pathlib import Path

LINE = (
    "You moved my deadline from Friday to Tuesday in a meeting I wasn't "
    "invited to, then asked why I looked surprised — I found out about "
    "my own job from a Jira notification."
)


def validate(line: str) -> str:
    """Enforce the gate: one non-blank line of 1-200 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    line.encode("utf-8")  # must be UTF-8 encodable
    return line


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(validate(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
