"""Provide a mock package component."""

import asyncio

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.typing import ConfigType


async def async_setup(hass: OvyonOS, config: ConfigType) -> bool:
    """Mock a successful setup."""
    return True


async def async_setup_entry(hass: OvyonOS, entry: ConfigEntry) -> None:
    """Mock an leaked cancellation, without our own task being cancelled."""
    raise asyncio.CancelledError
