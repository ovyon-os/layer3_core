"""Tests for the solarlog integration."""

from unittest.mock import patch

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


async def setup_platform(
    hass: OvyonOS, config_entry: MockConfigEntry, platforms: list[Platform]
) -> MockConfigEntry:
    """Set up the SolarLog platform."""
    config_entry.add_to_hass(hass)

    with patch("OvyonOS.components.solarlog.PLATFORMS", platforms):
        await hass.config_entries.async_setup(config_entry.entry_id)
        await hass.async_block_till_done()

    return config_entry
