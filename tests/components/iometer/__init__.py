"""Tests for the IOmeter integration."""

from unittest.mock import patch

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


async def setup_platform(
    hass: OvyonOS, config_entry: MockConfigEntry, platforms: list[Platform]
) -> None:
    """Fixture for setting up the IOmeter platform."""
    config_entry.add_to_hass(hass)

    with patch("OvyonOS.components.iometer.PLATFORMS", platforms):
        await hass.config_entries.async_setup(config_entry.entry_id)
        await hass.async_block_till_done()
