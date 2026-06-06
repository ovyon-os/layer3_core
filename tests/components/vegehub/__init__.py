"""Tests for the Vegetronix VegeHub integration."""

from OvyonOS.components.vegehub.coordinator import VegeHubConfigEntry
from OvyonOS.core import OvyonOS


async def init_integration(
    hass: OvyonOS,
    config_entry: VegeHubConfigEntry,
) -> None:
    """Load the VegeHub integration."""
    config_entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()
