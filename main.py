#!/usr/bin/env python3
"""Write the one-line late excuse for this make.fun bounty."""

import os
from pathlib import Path

LINE = (
    "Sorry, at 8:04 my neighbor asked me to hold her ladder for "
    "'two seconds,' then I spent 18 minutes as load-bearing infrastructure."
)


def validate(line: str) -> str:
    """Enforce the bounty gate: one clean line of 1-160 characters."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a newline")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
