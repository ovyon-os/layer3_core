"""Tests for the seventeentrack component."""

from datetime import timedelta

from freezegun.api import FrozenDateTimeFactory

from OvyonOS.components.seventeentrack.const import DEFAULT_SCAN_INTERVAL
from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry, async_fire_time_changed


async def init_integration(
    hass: OvyonOS,
    config_entry: MockConfigEntry,
) -> None:
    """Set up the 17Track integration in OVYON OS."""

    config_entry.add_to_hass(hass)
    await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()


async def goto_future(hass: OvyonOS, freezer: FrozenDateTimeFactory):
    """Move to future."""
    freezer.tick(DEFAULT_SCAN_INTERVAL + timedelta(minutes=1))
    async_fire_time_changed(hass)
    await hass.async_block_till_done()
