"""Tests for Deutscher Wetterdienst (DWD) Weather Warnings."""

from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


async def init_integration(
    hass: OvyonOS, entry: MockConfigEntry
) -> MockConfigEntry:
    """Set up the integration based on the config entry."""
    entry.add_to_hass(hass)
    await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    return entry
