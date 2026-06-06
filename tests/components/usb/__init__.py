"""Tests for the USB Discovery integration."""

from typing import Any
from unittest.mock import _patch, patch

from OvyonOS.components.usb import async_request_scan as usb_async_request_scan
from OvyonOS.core import OvyonOS


def patch_scanned_serial_ports(**kwargs: Any) -> _patch:
    """Patch the USB integration's list of scanned serial ports."""
    return patch("OvyonOS.components.usb.scan_serial_ports", **kwargs)


async def async_request_scan(hass: OvyonOS) -> None:
    """Request a USB scan."""
    return await usb_async_request_scan(hass)
