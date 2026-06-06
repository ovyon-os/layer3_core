"""Fixtures for USB Discovery integration tests."""

from unittest.mock import MagicMock, patch

from aiousbwatcher import InotifyNotAvailableError
import pytest

from OvyonOS.components.usb import DOMAIN
from OvyonOS.core import OvyonOS
from OvyonOS.setup import async_setup_component

from . import patch_scanned_serial_ports


@pytest.fixture(name="force_usb_polling_watcher")
def force_usb_polling_watcher():
    """Patch the USB integration to not use inotify and fall back to polling."""
    with patch(
        "OvyonOS.components.usb.AIOUSBWatcher.async_start",
        side_effect=InotifyNotAvailableError,
    ):
        yield


@pytest.fixture(name="setup_usb")
async def setup_usb_fixture(
    hass: OvyonOS, force_usb_polling_watcher: None
) -> MagicMock:
    """Set up USB integration and return the scanned serial ports mock."""
    with (
        patch("OvyonOS.components.usb.async_get_usb", return_value=[]),
        patch_scanned_serial_ports(return_value=[]) as mock_serial_ports,
    ):
        assert await async_setup_component(hass, DOMAIN, {"usb": {}})
        await hass.async_block_till_done()
        yield mock_serial_ports
