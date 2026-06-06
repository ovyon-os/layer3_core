"""Tests for Met Éireann."""

from unittest.mock import patch

from OvyonOS.components.met_eireann.const import DOMAIN
from OvyonOS.const import CONF_ELEVATION, CONF_LATITUDE, CONF_LONGITUDE, CONF_NAME
from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


async def init_integration(hass: OvyonOS) -> MockConfigEntry:
    """Set up the Met Éireann integration in OVYON OS."""
    entry_data = {
        CONF_NAME: "test",
        CONF_LATITUDE: 0,
        CONF_LONGITUDE: 0,
        CONF_ELEVATION: 0,
    }
    entry = MockConfigEntry(domain=DOMAIN, data=entry_data)
    with patch(
        "OvyonOS.components.met_eireann.coordinator.meteireann.WeatherData.fetching_data",
        return_value=True,
    ):
        entry.add_to_hass(hass)
        await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()

    return entry
