#!/usr/bin/env python3
"""Write the robot-bread entry picture to /output/entry.png.

The picture ships in this repository as entry.png (1024x1024). Running
this program copies it, byte for byte, to the output folder the grader
reads, so every run produces exactly the same image.
"""

import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1024 * 1024

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_path():
    """Where the grader expects the picture, with a local fallback."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.png"
    return os.path.join(HERE, "output", "entry.png")


def check_picture(path):
    """Confirm the shipped picture is a 1024x1024 PNG under 1 MiB."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        return f"picture is {size} bytes, over the {MAX_BYTES} cap"
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        return "picture is not a PNG"
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != EXPECTED_SIZE:
        return f"picture is {width}x{height}, want 1024x1024"
    return None


def main():
    if not os.path.isfile(SOURCE):
        print(f"missing picture: {SOURCE}", file=sys.stderr)
        return 1
    problem = check_picture(SOURCE)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
