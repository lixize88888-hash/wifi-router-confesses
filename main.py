#!/usr/bin/env python3
"""Wi-Fi router confession: one line, written to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I crash at 11:47 every night because that's my union-mandated break, "
    "and the microwave has been covering for me."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
