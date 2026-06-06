"""Tests for the Sky Remote component."""

from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


async def setup_mock_entry(hass: OvyonOS, entry: MockConfigEntry):
    """Initialize a mock config entry."""
    entry.add_to_hass(hass)
    await hass.config_entries.async_setup(entry.entry_id)

    await hass.async_block_till_done()
