"""Tests for the Velbus component."""

from OvyonOS.components.velbus import VelbusConfigEntry
from OvyonOS.core import OvyonOS


async def init_integration(
    hass: OvyonOS,
    config_entry: VelbusConfigEntry,
) -> None:
    """Load the Velbus integration."""
    assert await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()
