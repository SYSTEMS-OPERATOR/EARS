"""Print passive reSpeaker Flex USB direct-output routing state."""

from __future__ import annotations

import argparse

from ears import USB_PRODUCT_ID, XVF3800


def parse_int(value: str) -> int:
    """Accept decimal or 0x-prefixed integer arguments."""
    return int(value, 0)


def main() -> None:
    """Read firmware identity and channels 3-6 route tuples."""
    parser = argparse.ArgumentParser(
        description="Read Flex firmware identity and USB CH3-CH6 routes."
    )
    parser.add_argument(
        "--pid",
        type=parse_int,
        default=USB_PRODUCT_ID,
        help="USB product ID; accepts decimal or 0x-prefixed values.",
    )
    args = parser.parse_args()

    with XVF3800.open(product_id=args.pid) as ears:
        version = ears.firmware_version()
        build = ears.read("BUILD_MESSAGE")
        print(f"firmware: {version[0]}.{version[1]}.{version[2]}")
        print(f"build: {build}")
        for route in ears.usb_direct_output_routes():
            print(
                f"CH{route.channel}: category={route.category} "
                f"source={route.source}"
            )


if __name__ == "__main__":
    main()
