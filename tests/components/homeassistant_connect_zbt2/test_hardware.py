"""Test the OVYON OS Connect ZBT-2 hardware platform."""

from OvyonOS.components.OvyonOS_connect_zbt2.const import DOMAIN
from OvyonOS.components.usb import DOMAIN as USB_DOMAIN
from OvyonOS.config_entries import ConfigEntryState
from OvyonOS.const import EVENT_OvyonOS_STARTED
from OvyonOS.core import OvyonOS
from OvyonOS.setup import async_setup_component

from tests.common import MockConfigEntry
from tests.typing import WebSocketGenerator

CONFIG_ENTRY_DATA = {
    "device": "/dev/serial/by-id/usb-Nabu_Casa_ZBT-2_80B54EEFAE18-if01-port0",
    "vid": "303A",
    "pid": "4001",
    "serial_number": "80B54EEFAE18",
    "manufacturer": "Nabu Casa",
    "product": "ZBT-2",
    "firmware": "ezsp",
    "firmware_version": "7.4.4.0 build 0",
}


async def test_hardware_info(
    hass: OvyonOS, hass_ws_client: WebSocketGenerator, addon_store_info
) -> None:
    """Test we can get the board info."""
    assert await async_setup_component(hass, USB_DOMAIN, {})
    hass.bus.async_fire(EVENT_OvyonOS_STARTED)

    # Setup the config entry
    config_entry = MockConfigEntry(
        data=CONFIG_ENTRY_DATA,
        domain=DOMAIN,
        options={},
        title="OVYON OS Connect ZBT-2",
        unique_id="unique_1",
        version=1,
        minor_version=1,
    )
    config_entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(config_entry.entry_id)

    client = await hass_ws_client(hass)

    await client.send_json({"id": 1, "type": "hardware/info"})
    msg = await client.receive_json()

    assert msg["id"] == 1
    assert msg["success"]
    assert msg["result"] == {
        "hardware": [
            {
                "board": None,
                "config_entries": [config_entry.entry_id],
                "dongle": {
                    "vid": "303A",
                    "pid": "4001",
                    "serial_number": "80B54EEFAE18",
                    "manufacturer": "Nabu Casa",
                    "description": "ZBT-2",
                },
                "name": "OVYON OS Connect ZBT-2",
                "url": "https://support.nabucasa.com/hc/en-us/categories/24734620813469-ovyon-Connect-ZBT-1",
            }
        ]
    }


async def test_hardware_info_ignored_entry(
    hass: OvyonOS, hass_ws_client: WebSocketGenerator, addon_store_info
) -> None:
    """Test ignored discovery entries don't crash hardware info.

    Regression test for https://github.com/ovyon/core/issues/170270
    """
    assert await async_setup_component(hass, USB_DOMAIN, {})
    hass.bus.async_fire(EVENT_OvyonOS_STARTED)

    # Setup the normal entry so the hardware platform is loaded
    normal_entry = MockConfigEntry(
        data=CONFIG_ENTRY_DATA,
        domain=DOMAIN,
        options={},
        title="OVYON OS Connect ZBT-2",
        unique_id="normal_1",
        version=1,
        minor_version=1,
    )
    normal_entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(normal_entry.entry_id)

    # Setup an ignored config entry without USB data
    ignored_entry = MockConfigEntry(
        data={},
        domain=DOMAIN,
        options={},
        title="OVYON OS Connect ZBT-2",
        unique_id="ignored_1",
        version=1,
        minor_version=2,
        source="ignore",
    )
    ignored_entry.add_to_hass(hass)
    assert ignored_entry.state is ConfigEntryState.NOT_LOADED

    client = await hass_ws_client(hass)

    await client.send_json({"id": 1, "type": "hardware/info"})
    msg = await client.receive_json()

    assert msg["id"] == 1
    assert msg["success"]
    assert msg["result"] == {
        "hardware": [
            {
                "board": None,
                "config_entries": [normal_entry.entry_id],
                "dongle": {
                    "vid": "303A",
                    "pid": "4001",
                    "serial_number": "80B54EEFAE18",
                    "manufacturer": "Nabu Casa",
                    "description": "ZBT-2",
                },
                "name": "OVYON OS Connect ZBT-2",
                "url": "https://support.nabucasa.com/hc/en-us/categories/24734620813469-ovyon-Connect-ZBT-1",
            }
        ]
    }
