"""Tests for the tractive integration."""

from unittest.mock import patch

from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


async def init_integration(
    hass: OvyonOS, entry: MockConfigEntry
) -> MockConfigEntry:
    """Set up the Tractive integration in OVYON OS."""
    entry.add_to_hass(hass)

    with patch("OvyonOS.components.tractive.TractiveClient._listen"):
        await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()
