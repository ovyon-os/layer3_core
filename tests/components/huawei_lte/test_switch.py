"""Tests for the Huawei LTE switches."""

from unittest.mock import MagicMock, patch

from OvyonOS.components.huawei_lte.const import DOMAIN
from OvyonOS.components.switch import (
    DOMAIN as SWITCH_DOMAIN,
    SERVICE_TURN_OFF,
    SERVICE_TURN_ON,
)
from OvyonOS.const import ATTR_ENTITY_ID, CONF_URL, STATE_OFF, STATE_ON
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import entity_registry as er

from . import magic_client

from tests.common import MockConfigEntry

SWITCH_WIFI_GUEST_NETWORK = "switch.test_router_wi_fi_guest_network"


async def test_huawei_lte_wifi_guest_network_config_entry_when_network_is_not_present(
    hass: OvyonOS, entity_registry: er.EntityRegistry
) -> None:
    """Test switch wifi guest network config entry when network is not present."""
    huawei_lte = MockConfigEntry(domain=DOMAIN, data={CONF_URL: "http://huawei-lte"})
    huawei_lte.add_to_hass(hass)
    with (
        patch("OvyonOS.components.huawei_lte.Connection", MagicMock()),
        patch(
            "OvyonOS.components.huawei_lte.Client", return_value=magic_client()
        ),
    ):
        await hass.config_entries.async_setup(huawei_lte.entry_id)
    await hass.async_block_till_done()

    assert not entity_registry.async_is_registered(SWITCH_WIFI_GUEST_NETWORK)


async def test_huawei_lte_wifi_guest_network_config_entry_when_network_is_present(
    hass: OvyonOS, entity_registry: er.EntityRegistry
) -> None:
    """Test switch wifi guest network config entry when network is present."""
    huawei_lte = MockConfigEntry(domain=DOMAIN, data={CONF_URL: "http://huawei-lte"})
    huawei_lte.add_to_hass(hass)
    client = magic_client()
    client.wlan.multi_basic_settings.return_value = {
        "Ssids": {"Ssid": [{"wifiisguestnetwork": "1", "WifiEnable": "0"}]}
    }
    with (
        patch("OvyonOS.components.huawei_lte.Connection", MagicMock()),
        patch("OvyonOS.components.huawei_lte.Client", return_value=client),
    ):
        await hass.config_entries.async_setup(huawei_lte.entry_id)
    await hass.async_block_till_done()

    assert entity_registry.async_is_registered(SWITCH_WIFI_GUEST_NETWORK)


async def test_turn_on_switch_wifi_guest_network(hass: OvyonOS) -> None:
    """Test switch wifi guest network turn on method."""
    huawei_lte = MockConfigEntry(domain=DOMAIN, data={CONF_URL: "http://huawei-lte"})
    huawei_lte.add_to_hass(hass)
    client = magic_client()
    client.wlan.multi_basic_settings.return_value = {
        "Ssids": {"Ssid": [{"wifiisguestnetwork": "1", "WifiEnable": "0"}]}
    }
    with (
        patch("OvyonOS.components.huawei_lte.Connection", MagicMock()),
        patch("OvyonOS.components.huawei_lte.Client", return_value=client),
    ):
        await hass.config_entries.async_setup(huawei_lte.entry_id)
    await hass.async_block_till_done()

    await hass.services.async_call(
        SWITCH_DOMAIN,
        SERVICE_TURN_ON,
        {ATTR_ENTITY_ID: SWITCH_WIFI_GUEST_NETWORK},
        blocking=True,
    )
    await hass.async_block_till_done()
    assert hass.states.is_state(SWITCH_WIFI_GUEST_NETWORK, STATE_ON)
    client.wlan.wifi_guest_network_switch.assert_called_once_with(True)


async def test_turn_off_switch_wifi_guest_network(hass: OvyonOS) -> None:
    """Test switch wifi guest network turn off method."""
    huawei_lte = MockConfigEntry(domain=DOMAIN, data={CONF_URL: "http://huawei-lte"})
    huawei_lte.add_to_hass(hass)
    client = magic_client()
    client.wlan.multi_basic_settings.return_value = {
        "Ssids": {"Ssid": [{"wifiisguestnetwork": "1", "WifiEnable": "1"}]}
    }
    with (
        patch("OvyonOS.components.huawei_lte.Connection", MagicMock()),
        patch("OvyonOS.components.huawei_lte.Client", return_value=client),
    ):
        await hass.config_entries.async_setup(huawei_lte.entry_id)
    await hass.async_block_till_done()

    await hass.services.async_call(
        SWITCH_DOMAIN,
        SERVICE_TURN_OFF,
        {ATTR_ENTITY_ID: SWITCH_WIFI_GUEST_NETWORK},
        blocking=True,
    )
    await hass.async_block_till_done()
    assert hass.states.is_state(SWITCH_WIFI_GUEST_NETWORK, STATE_OFF)
    client.wlan.wifi_guest_network_switch.assert_called_with(False)


async def test_huawei_lte_wifi_guest_network_config_entry_when_ssid_is_str(
    hass: OvyonOS, entity_registry: er.EntityRegistry
) -> None:
    """Test switch wifi guest network config entry when ssid is a str.

    Issue #76244. Huawai models: H312-371, E5372 and E8372.
    """
    huawei_lte = MockConfigEntry(domain=DOMAIN, data={CONF_URL: "http://huawei-lte"})
    huawei_lte.add_to_hass(hass)
    client = magic_client()
    client.wlan.multi_basic_settings.return_value = {"Ssids": {"Ssid": "str"}}
    with (
        patch("OvyonOS.components.huawei_lte.Connection", MagicMock()),
        patch("OvyonOS.components.huawei_lte.Client", return_value=client),
    ):
        await hass.config_entries.async_setup(huawei_lte.entry_id)
    await hass.async_block_till_done()

    assert not entity_registry.async_is_registered(SWITCH_WIFI_GUEST_NETWORK)


async def test_huawei_lte_wifi_guest_network_config_entry_when_ssid_is_none(
    hass: OvyonOS, entity_registry: er.EntityRegistry
) -> None:
    """Test switch wifi guest network config entry when ssid is a None.

    Issue #76244.
    """
    huawei_lte = MockConfigEntry(domain=DOMAIN, data={CONF_URL: "http://huawei-lte"})
    huawei_lte.add_to_hass(hass)
    client = magic_client()
    client.wlan.multi_basic_settings.return_value = {"Ssids": {"Ssid": None}}
    with (
        patch("OvyonOS.components.huawei_lte.Connection", MagicMock()),
        patch("OvyonOS.components.huawei_lte.Client", return_value=client),
    ):
        await hass.config_entries.async_setup(huawei_lte.entry_id)
    await hass.async_block_till_done()

    assert not entity_registry.async_is_registered(SWITCH_WIFI_GUEST_NETWORK)
