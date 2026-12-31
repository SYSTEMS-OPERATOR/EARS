"""Auditory hardware interfaces for the SOPHY EARS project."""

from .xvf3800 import (
    DeviceNotFoundError,
    DirectionOfArrival,
    UnsupportedFirmwareError,
    USBDirectOutputRoute,
    USB_PRODUCT_ID,
    XVF3800,
    XVF3800Error,
)

__all__ = [
    "DeviceNotFoundError",
    "DirectionOfArrival",
    "UnsupportedFirmwareError",
    "USBDirectOutputRoute",
    "USB_PRODUCT_ID",
    "XVF3800",
    "XVF3800Error",
]
