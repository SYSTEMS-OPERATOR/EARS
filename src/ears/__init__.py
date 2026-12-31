"""Auditory hardware interfaces for the SOPHY EARS project."""

from .xvf3800 import (
    USB_PRODUCT_ID,
    XVF3800,
    DeviceNotFoundError,
    DirectionOfArrival,
    USBDirectOutputRoute,
    UnsupportedFirmwareError,
    XVF3800Error,
)

__all__ = [
    "USB_PRODUCT_ID",
    "DeviceNotFoundError",
    "DirectionOfArrival",
    "USBDirectOutputRoute",
    "UnsupportedFirmwareError",
    "XVF3800",
    "XVF3800Error",
]
