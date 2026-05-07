#!/usr/bin/env python3
"""Small cross-platform serial sender for STM32 labs."""

from __future__ import annotations

import argparse
import sys
import time


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", required=True, help="COM port such as COM5")
    parser.add_argument("--baud", type=int, default=115200)
    parser.add_argument("--text", help="Text to send. Python escapes are decoded.")
    parser.add_argument("--hex", dest="hex_bytes", help="HEX bytes, e.g. 'BB 02 03 00 CC'")
    parser.add_argument("--read-ms", type=int, default=800)
    parser.add_argument("--delay-ms", type=int, default=100)
    args = parser.parse_args()

    if bool(args.text) == bool(args.hex_bytes):
        parser.error("Use exactly one of --text or --hex")

    try:
        import serial
    except Exception:
        print("pyserial is missing. Install with: python -m pip install pyserial", file=sys.stderr)
        return 2

    if args.text is not None:
        payload = args.text.encode("utf-8").decode("unicode_escape").encode("latin1")
    else:
        payload = bytes.fromhex(args.hex_bytes or "")

    with serial.Serial(args.port, args.baud, timeout=0.05) as ser:
        time.sleep(args.delay_ms / 1000)
        ser.reset_input_buffer()
        ser.write(payload)
        ser.flush()

        deadline = time.monotonic() + args.read_ms / 1000
        chunks: list[bytes] = []
        while time.monotonic() < deadline:
            data = ser.read(256)
            if data:
                chunks.append(data)
            else:
                time.sleep(0.02)

    if chunks:
        raw = b"".join(chunks)
        print(raw.decode("utf-8", errors="replace"), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
