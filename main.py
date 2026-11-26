#!/usr/bin/env python3
"""Rename the Planet - entry program.

Writes one line (under 200 characters) to /output/entry.txt: a funny new
name for Mars, with the why in the same breath.
"""

import os

LINE = "Mars is now The Red Flag \u2014 dusty, freezing, and everyone who visits it stops texting back."

def main():
    # The gate accepts 1 to 200 characters; fail loudly instead of
    # submitting an invalid line.
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, must be 1-200"
    os.makedirs("/output", exist_ok=True)
    old_umask = os.umask(0o022)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
        os.chmod("/output/entry.txt", 0o644)
    finally:
        os.umask(old_umask)
    print(f"wrote {len(LINE)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
