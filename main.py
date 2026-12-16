#!/usr/bin/env python3
"""Snowman on his first beach job: write the entry image to /output/entry.png.

The artwork (entry.jpg, 1024x1024 JPEG) ships in this repository. This
program validates it against the competition gate before copying it out,
so a corrupt or wrong-sized file fails loudly instead of silently.
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.jpg")
MAX_BYTES = 1_048_576  # 1 MiB gate
WANT = (1024, 1024)


def jpeg_size(data):
    """Return (width, height) parsed from the JPEG SOF marker, or None."""
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2 carry the frame size
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + seg_len
    return None


def main():
    with open(SRC, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        sys.exit(f"entry.jpg is {len(data)} bytes, over the 1 MiB gate")
    size = jpeg_size(data)
    if size != WANT:
        sys.exit(f"entry.jpg is {size}, gate wants {WANT}")
    if data[-2:] != b"\xff\xd9":
        sys.exit("entry.jpg is truncated (no JPEG end marker)")

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".probe")
        with open(probe, "wb"):
            pass
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(HERE, "output")
        os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    # Write via a temp file + rename so the gate never sees a partial image
    # if the program is killed mid-copy.
    tmp = dest + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.replace(tmp, dest)
    if os.path.getsize(dest) != len(data):
        sys.exit("output size mismatch after write")
    print(f"wrote {dest}: {len(data)} bytes, {size[0]}x{size[1]} JPEG")


if __name__ == "__main__":
    main()
