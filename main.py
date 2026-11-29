"""Entry program for the 28 November 2026 news-image bounty.

The front page was rendered at build time by draw.py and ships in this
repository as entry.png. This program copies those bytes unchanged into
the output directory. It uses only the standard library and no network,
so every run writes exactly the same file.

Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576  # the bounty gate allows at most 1 MiB


def check_source(source):
    """Refuse anything but a whole, in-limit PNG before copying it."""
    size = os.path.getsize(source)
    if size == 0 or size > MAX_BYTES:
        sys.exit(f"entry.png is {size} bytes, outside the 1 MiB gate")
    with open(source, "rb") as fh:
        if fh.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            sys.exit("entry.png does not start with the PNG signature")
    return size


def copy_file(source, target, expected_size):
    written = 0
    with open(source, "rb") as src, open(target, "wb") as dst:
        while True:
            block = src.read(65536)
            if not block:
                break
            dst.write(block)
            written += len(block)
    if written != expected_size:
        sys.exit(f"copied {written} bytes, expected {expected_size}")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    size = check_source(source)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    copy_file(source, os.path.join(out_dir, "entry.png"), size)


if __name__ == "__main__":
    main()
