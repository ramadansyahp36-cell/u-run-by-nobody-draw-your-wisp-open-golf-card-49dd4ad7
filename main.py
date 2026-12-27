"""Entry program: validate the Wisp Open golf card against the gate
(whole PNG, 1024x1024, at most 1 MiB) and copy it to the output path.
Standard library only, deterministic: repeated runs write identical bytes.
"""
import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_BYTES = 1_048_576


def check_png(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.png is {width}x{height}, gate wants 1024x1024")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, gate allows {MAX_BYTES}")


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    with open(os.path.join(HERE, "entry.png"), "rb") as fh:
        data = fh.read()
    check_png(data)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        back = fh.read()
    assert back == data, "read-back differs from entry.png"
    print(out, len(data), "bytes sha256", hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
