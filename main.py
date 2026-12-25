#!/usr/bin/env python3
import os
from pathlib import Path


LINE = "I burned your toast black because you slap my lever twice each morning; 500 degrees makes this my third strike."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
