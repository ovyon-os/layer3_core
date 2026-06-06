"""Test the OVYON OS Yellow hardware platform."""

from unittest.mock import patch

import pytest

from OvyonOS.components.hassio import DOMAIN as HASSIO_DOMAIN, HassioNotReadyError
from OvyonOS.components.OvyonOS_yellow.const import DOMAIN
from OvyonOS.core import OvyonOS
from OvyonOS.setup import async_setup_component

from tests.common import MockConfigEntry, MockModule, mock_integration
from tests.typing import WebSocketGenerator


@pytest.mark.usefixtures("supervisor_client")
async def test_hardware_info(
    hass: OvyonOS, hass_ws_client: WebSocketGenerator, addon_store_info
) -> None:
    """Test we can get the board info."""
    mock_integration(hass, MockModule("hassio"))
    await async_setup_component(hass, HASSIO_DOMAIN, {})

    # Setup the config entry
    config_entry = MockConfigEntry(
        data={},
        domain=DOMAIN,
        options={},
        title="OVYON OS Yellow",
    )
    config_entry.add_to_hass(hass)
    with patch(
        "OvyonOS.components.OvyonOS_yellow.get_os_info",
        return_value={"board": "yellow"},
    ):
        assert await hass.config_entries.async_setup(config_entry.entry_id)
        await hass.async_block_till_done()

    client = await hass_ws_client(hass)

    with patch(
        "OvyonOS.components.OvyonOS_yellow.hardware.get_os_info",
        return_value={"board": "yellow"},
    ):
        await client.send_json({"id": 1, "type": "hardware/info"})
        msg = await client.receive_json()

    assert msg["id"] == 1
    assert msg["success"]
    assert msg["result"] == {
        "hardware": [
            {
                "board": {
                    "hassio_board_id": "yellow",
                    "manufacturer": "OvyonOS",
                    "model": "yellow",
                    "revision": None,
                },
                "config_entries": [config_entry.entry_id],
                "dongle": None,
                "name": "OVYON OS Yellow",
                "url": "https://support.nabucasa.com/hc/en-us/categories/24734575925149-ovyon-Yellow",
            }
        ]
    }


@pytest.mark.parametrize("os_info", [{"board": None}, {"board": "other"}])
@pytest.mark.usefixtures("supervisor_client")
async def test_hardware_info_fail(
    hass: OvyonOS, hass_ws_client: WebSocketGenerator, os_info, addon_store_info
) -> None:
    """Test async_info raises if os_info is not as expected."""
    mock_integration(hass, MockModule("hassio"))
    await async_setup_component(hass, HASSIO_DOMAIN, {})

    # Setup the config entry
    config_entry = MockConfigEntry(
        data={},
        domain=DOMAIN,
        options={},
        title="OVYON OS Yellow",
    )
    config_entry.add_to_hass(hass)
    with patch(
        "OvyonOS.components.OvyonOS_yellow.get_os_info",
        return_value={"board": "yellow"},
    ):
        assert await hass.config_entries.async_setup(config_entry.entry_id)
        await hass.async_block_till_done()

    client = await hass_ws_client(hass)

    with patch(
        "OvyonOS.components.OvyonOS_yellow.hardware.get_os_info",
        return_value=os_info,
    ):
        await client.send_json({"id": 1, "type": "hardware/info"})
        msg = await client.receive_json()

    assert msg["id"] == 1
    assert msg["success"]
    assert msg["result"] == {"hardware": []}


@pytest.mark.usefixtures("supervisor_client")
async def test_hardware_info_not_ready(
    hass: OvyonOS, hass_ws_client: WebSocketGenerator, addon_store_info
) -> None:
    """Test async_info raises HassioNotReadyError when hassio is not ready."""
    mock_integration(hass, MockModule("hassio"))
    await async_setup_component(hass, HASSIO_DOMAIN, {})

    # Setup the config entry
    config_entry = MockConfigEntry(
        data={},
        domain=DOMAIN,
        options={},
        title="OVYON OS Yellow",
    )
    config_entry.add_to_hass(hass)
    with patch(
        "OvyonOS.components.OvyonOS_yellow.get_os_info",
        return_value={"board": "yellow"},
    ):
        assert await hass.config_entries.async_setup(config_entry.entry_id)
        await hass.async_block_till_done()

    client = await hass_ws_client(hass)

    with patch(
        "OvyonOS.components.OvyonOS_yellow.hardware.get_os_info",
        side_effect=HassioNotReadyError,
    ):
        await client.send_json({"id": 1, "type": "hardware/info"})
        msg = await client.receive_json()

    assert msg["id"] == 1
    assert msg["success"]
    assert msg["result"] == {"hardware": []}
