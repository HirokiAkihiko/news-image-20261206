#!/usr/bin/env python3
"""Entry program for news-image-20261206.

The image is drawn by draw_news.py (kept in the build workspace) and
shipped here as entry.png. This program only copies those exact bytes
to /output/entry.png, so both scored runs write identical output.
No network is used.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DEST = os.path.join(DEST_DIR, "entry.png")


def main():
    if not os.path.isfile(SOURCE):
        print("entry.png is missing next to main.py", file=sys.stderr)
        return 1
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    size = os.path.getsize(DEST)
    print(f"wrote {DEST} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
