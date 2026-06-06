"""Tests for the Marantz Infrared integration setup."""

from OvyonOS.config_entries import ConfigEntryState
from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


async def test_setup_and_unload_entry(
    hass: OvyonOS, init_integration: MockConfigEntry
) -> None:
    """Test setting up and unloading a config entry."""
    entry = init_integration
    assert entry.state is ConfigEntryState.LOADED

    await hass.config_entries.async_unload(entry.entry_id)
    await hass.async_block_till_done()

    assert entry.state is ConfigEntryState.NOT_LOADED
