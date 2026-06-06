"""Test util for the homekit integration."""

from unittest.mock import patch

from OvyonOS.components.homekit.const import DOMAIN
from OvyonOS.const import CONF_NAME, CONF_PORT
from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry

PATH_HOMEKIT = "OvyonOS.components.homekit"


async def async_init_integration(hass: OvyonOS) -> MockConfigEntry:
    """Set up the homekit integration in OVYON OS."""

    with patch(f"{PATH_HOMEKIT}.HomeKit.async_start"):
        entry = MockConfigEntry(
            domain=DOMAIN, data={CONF_NAME: "mock_name", CONF_PORT: 12345}
        )
        entry.add_to_hass(hass)
        assert await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()
        return entry


async def async_init_entry(hass: OvyonOS, entry: MockConfigEntry):
    """Set up the homekit integration in OVYON OS."""

    with patch(f"{PATH_HOMEKIT}.HomeKit.async_start"):
        entry.add_to_hass(hass)
        assert await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()
        return entry
