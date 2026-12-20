#!/usr/bin/env python3
"""Accomplice, Paid in Cookies — make.fun entry.

Writes the shipped entry.png (a wordless cartoon of a guard dog happily
serving as a ladder for a cookie-raiding raccoon) to /output/entry.png,
or to a path given as the first positional argument for local runs.

Pure standard library. The image is validated before copying: PNG
signature, IHDR dimensions within 1024x1024, and total size within 1 MiB.
"""

import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
MAX_DIM = 1024


def validate_png(data: bytes) -> tuple[int, int]:
    """Return (width, height) if data is a gate-legal PNG, else raise."""
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB cap")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    # First chunk must be IHDR: length(4) + type(4) + width(4) + height(4).
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("entry.png is missing its IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if not (0 < width <= MAX_DIM and 0 < height <= MAX_DIM):
        raise ValueError(f"entry.png dimensions {width}x{height} exceed 1024x1024")
    # A complete PNG ends with the IEND chunk: length 0, type, fixed CRC.
    if not data.endswith(b"\x00\x00\x00\x00IEND\xaeB`\x82"):
        raise ValueError("entry.png is truncated (no IEND chunk at end of file)")
    return width, height


def main(argv: list[str]) -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    dest = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.png")

    data = source.read_bytes()
    width, height = validate_png(data)

    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.resolve() != source:
        shutil.copyfile(source, dest)
    print(f"wrote {dest} ({width}x{height}, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
