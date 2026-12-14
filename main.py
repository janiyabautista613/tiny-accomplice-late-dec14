#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one short, funny, believable excuse for being late."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — my toddler hid one shoe, "
    "then helped me look for it like a tiny accomplice."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
