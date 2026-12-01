#!/usr/bin/env python3
"""Release Notes From Real Life entry: one changelog line for the washing machine's missing-sock bug."""
from pathlib import Path

ENTRY = "BUG-4417 \u2014 The washing machine now returns socks in pairs of one. The missing sock has been logged as a feature and closed as won't fix."

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
