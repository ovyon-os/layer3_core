"""Tests for the youless component."""

import requests_mock

from OvyonOS.components.youless.const import DOMAIN
from OvyonOS.const import CONF_DEVICE, CONF_HOST
from OvyonOS.core import OvyonOS

from tests.common import (
    MockConfigEntry,
    async_load_json_array_fixture,
    async_load_json_object_fixture,
)


async def init_component(hass: OvyonOS) -> MockConfigEntry:
    """Check if the setup of the integration succeeds."""
    with requests_mock.Mocker() as mock:
        mock.get(
            "http://1.1.1.1/d",
            json=await async_load_json_object_fixture(hass, "device.json", DOMAIN),
        )
        mock.get(
            "http://1.1.1.1/e",
            json=await async_load_json_array_fixture(hass, "enologic.json", DOMAIN),
            headers={"Content-Type": "application/json"},
        )
        mock.get(
            "http://1.1.1.1/f",
            json=await async_load_json_object_fixture(hass, "phase.json", DOMAIN),
            headers={"Content-Type": "application/json"},
        )

        entry = MockConfigEntry(
            domain=DOMAIN,
            title="localhost",
            data={CONF_HOST: "1.1.1.1", CONF_DEVICE: "localhost"},
        )
        entry.add_to_hass(hass)

        await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()

    return entry
