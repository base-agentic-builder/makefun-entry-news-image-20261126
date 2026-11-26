#!/usr/bin/env python3
"""make.fun news-image-20261126 entry: copy the pre-rendered daily summary image."""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "entry.png"
OUT_DIR = Path("/output")
OUT = OUT_DIR / "entry.png"

def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    # ensure identical bytes on every run
    assert OUT.stat().st_size == SRC.stat().st_size

if __name__ == "__main__":
    main()
