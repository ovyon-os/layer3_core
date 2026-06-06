"""Tests for the Watts Vision integration."""

from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


async def setup_integration(
    hass: OvyonOS,
    config_entry: MockConfigEntry,
) -> None:
    """Set up the Watts Vision integration for testing."""
    config_entry.add_to_hass(hass)
    await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()
