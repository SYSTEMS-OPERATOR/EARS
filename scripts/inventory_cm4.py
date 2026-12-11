#!/usr/bin/env python3
"""List USB and ALSA capture candidates without opening any device."""

import argparse
import json
from dataclasses import asdict

from ears.discovery import inventory


def usb_id(value: str) -> tuple[int, int]:
    try:
        vid, pid = (int(part, 16) for part in value.split(":"))
        if 0 <= vid <= 0xFFFF and 0 <= pid <= 0xFFFF:
            return vid, pid
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("expected hexadecimal VID:PID")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--usb-id", type=usb_id, required=True, action="append")
    args = parser.parse_args()
    try:
        devices = inventory(set(args.usb_id))
    except OSError as error:
        parser.exit(1, f"Cannot read Linux USB inventory: {error}\n")
    print(json.dumps([asdict(device) for device in devices], indent=2))


if __name__ == "__main__":
    main()
