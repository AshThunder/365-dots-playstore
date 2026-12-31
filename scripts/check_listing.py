#!/usr/bin/env python3
"""Check Google Play character limits for the en-US store listing."""
from pathlib import Path
import sys

folder = Path(__file__).resolve().parent.parent / "store-listing" / "en-US"
limits = {
    "title.txt": 30,
    "short-description.txt": 80,
    "full-description.txt": 4000,
    "release-notes.txt": 500,
}

failed = False
for name, limit in limits.items():
    text = (folder / name).read_text(encoding="utf-8").rstrip("\n")
    # Play counts UTF-16 code units in some fields; take the larger count to be safe.
    count = max(len(text), len(text.encode("utf-16-le")) // 2)
    ok = 0 < count <= limit
    failed |= not ok
    print(f"{'OK' if ok else 'FAIL'} {name}: {count}/{limit}")

sys.exit(1 if failed else 0)
