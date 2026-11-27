"""Entry builder for news-image-20261127.

Reads the bundled entry.png, validates it against the contest gate
(PNG signature + IHDR, <= 1 MiB, <= 1024x1024), then copies the bytes
unchanged to $MAKEFUN_OUTPUT_DIR/entry.png and prints a JSON receipt.
"""

import hashlib
import json
import os
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1 * 1024 * 1024
MAX_SIDE = 1024


def fail(message):
    print(json.dumps({"ok": False, "error": message}))
    return 1


def read_ihdr(data):
    # 8-byte signature, then the IHDR chunk: 4 len + 4 type + 13 data + 4 crc
    if data[:8] != PNG_SIGNATURE or data[12:16] != b"IHDR":
        return None
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def digest(data):
    return hashlib.sha256(data).hexdigest()


def build():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"

    if not source.is_file():
        return fail("entry.png not found next to main.py")

    blob = source.read_bytes()

    if len(blob) > MAX_BYTES:
        return fail(f"{len(blob)} bytes exceeds the {MAX_BYTES} byte limit")

    dims = read_ihdr(blob)
    if dims is None:
        return fail("not a PNG (bad signature or missing IHDR)")
    width, height = dims
    if width > MAX_SIDE or height > MAX_SIDE:
        return fail(f"{width}x{height} exceeds the {MAX_SIDE}x{MAX_SIDE} limit")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or here / "out")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(blob)  # byte-for-byte, no re-encode

    written = target.read_bytes()
    if len(written) != len(blob) or digest(written) != digest(blob):
        return fail("verification failed after write")

    print(json.dumps({
        "ok": True,
        "output": str(target),
        "width": width,
        "height": height,
        "bytes": len(blob),
        "sha256": digest(blob),
    }))
    return 0


if __name__ == "__main__":
    sys.exit(build())
