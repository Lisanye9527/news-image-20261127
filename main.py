#!/usr/bin/env python3
"""news-image-20261127 entry program.

The repository holds the finished front-page image in entry.png (Earth
wrapped in the lattice of a million newly cleared satellites, titled
with the day it sums up: 27 November 2026). This program copies those
bytes, unchanged, to the output path the harness asks for, so the two
scoring runs produce byte-identical files.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.png")


def digest(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    if not os.path.isfile(SOURCE) or os.path.getsize(SOURCE) == 0:
        print(f"entry image missing or empty: {SOURCE}", file=sys.stderr)
        return 1
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    if digest(dest) != digest(SOURCE):
        print("copied bytes differ from the stored image", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
