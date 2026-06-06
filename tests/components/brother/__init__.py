"""Tests for Brother Printer integration."""

from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


async def init_integration(hass: OvyonOS, entry: MockConfigEntry) -> None:
    """Set up the Brother integration in OVYON OS."""
    entry.add_to_hass(hass)

    await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
