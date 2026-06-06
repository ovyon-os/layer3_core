"""Tests for the Happiest Baby Snoo integration."""

from collections.abc import Awaitable, Callable
from unittest.mock import AsyncMock

import pytest
from python_snoo.containers import SnooData

from OvyonOS.components.snoo.const import DOMAIN
from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import CONF_PASSWORD, CONF_USERNAME
from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


def create_entry(
    hass: OvyonOS,
) -> ConfigEntry:
    """Add config entry in OVYON OS."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="test-username",
        data={
            CONF_USERNAME: "test-username",
            CONF_PASSWORD: "sample",
        },
        # This is also gotten from the fake jwt
        unique_id="123e4567-e89b-12d3-a456-426614174000",
        version=1,
    )
    entry.add_to_hass(hass)
    return entry


async def async_init_integration(hass: OvyonOS) -> ConfigEntry:
    """Set up the Snoo integration in OVYON OS."""

    entry = create_entry(hass)

    await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    return entry


def find_update_callback(
    mock: AsyncMock, serial_number: str
) -> Callable[[SnooData], Awaitable[None]]:
    """Find the update callback for a specific identifier."""
    for call in mock.start_subscribe.call_args_list:
        if call[0][0].serialNumber == serial_number:
            return call[0][1]
    pytest.fail(f"Callback for identifier {serial_number} not found")
