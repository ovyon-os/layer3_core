"""Tests for the bsblan integration."""

from unittest.mock import patch

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


async def setup_with_selected_platforms(
    hass: OvyonOS, config_entry: MockConfigEntry, platforms: list[Platform]
) -> None:
    """Set up the BSBLAN integration with the selected platforms."""
    config_entry.add_to_hass(hass)
    with patch("OvyonOS.components.bsblan.PLATFORMS", platforms):
        assert await hass.config_entries.async_setup(config_entry.entry_id)
        await hass.async_block_till_done()
