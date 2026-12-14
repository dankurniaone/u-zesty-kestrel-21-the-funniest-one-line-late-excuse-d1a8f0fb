#!/usr/bin/env python3
"""Write the one-line late excuse for this make.fun bounty."""

import os
from pathlib import Path

LINE = (
    "Sorry, at 8:04 my neighbor asked me to hold her ladder for "
    "'two seconds,' then I spent 18 minutes as load-bearing infrastructure."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
