#!/usr/bin/env python3
"""Loaf Achieved: emit the bundled picture as /output/entry.png."""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "loaf.png")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def validate_png(path: str) -> tuple[int, int, int]:
    """Return (width, height, size); raise ValueError if the gate would fail."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"asset size {size} outside 1..{MAX_BYTES} bytes")
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE:
        raise ValueError("asset is not a PNG")
    if header[12:16] != b"IHDR":
        raise ValueError("asset PNG has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if not (1 <= width <= MAX_SIDE and 1 <= height <= MAX_SIDE):
        raise ValueError(f"asset dimensions {width}x{height} exceed {MAX_SIDE}")
    return width, height, size


def main() -> int:
    if not os.path.isfile(ASSET):
        print(f"missing asset: {ASSET}", file=sys.stderr)
        return 1
    try:
        width, height, size = validate_png(ASSET)
    except (OSError, ValueError) as exc:
        print(f"invalid asset: {exc}", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Write beside the target, then rename, so a reader never sees a
    # half-copied entry.png and repeat runs stay byte-identical.
    tmp = OUTPUT + ".tmp"
    try:
        shutil.copyfile(ASSET, tmp)
        if validate_png(tmp) != (width, height, size):
            raise ValueError("copied asset failed re-validation")
        os.replace(tmp, OUTPUT)
    except (OSError, ValueError) as exc:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        print(f"write failed: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT} ({size} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
