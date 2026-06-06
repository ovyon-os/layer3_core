"""The tests for the Homematic notification platform."""

from unittest.mock import MagicMock, patch

from OvyonOS.components.notify import DOMAIN as NOTIFY_DOMAIN
from OvyonOS.core import OvyonOS
from OvyonOS.setup import async_setup_component

from tests.common import assert_setup_component


async def test_setup_full(hass: OvyonOS) -> None:
    """Test valid configuration."""
    with patch(
        "OvyonOS.components.homematic.HMConnection",
        return_value=MagicMock(),
    ):
        await async_setup_component(
            hass,
            "homematic",
            {"homematic": {"hosts": {"ccu2": {"host": "127.0.0.1"}}}},
        )
    with assert_setup_component(1, domain="notify") as handle_config:
        assert await async_setup_component(
            hass,
            "notify",
            {
                "notify": {
                    "name": "test",
                    "platform": "homematic",
                    "address": "NEQXXXXXXX",
                    "channel": 2,
                    "param": "SUBMIT",
                    "value": "1,1,108000,2",
                    "interface": "my-interface",
                }
            },
        )
    assert handle_config[NOTIFY_DOMAIN]


async def test_setup_without_optional(hass: OvyonOS) -> None:
    """Test valid configuration without optional."""
    with patch(
        "OvyonOS.components.homematic.HMConnection",
        return_value=MagicMock(),
    ):
        await async_setup_component(
            hass,
            "homematic",
            {"homematic": {"hosts": {"ccu2": {"host": "127.0.0.1"}}}},
        )
    with assert_setup_component(1, domain="notify") as handle_config:
        assert await async_setup_component(
            hass,
            "notify",
            {
                "notify": {
                    "name": "test",
                    "platform": "homematic",
                    "address": "NEQXXXXXXX",
                    "channel": 2,
                    "param": "SUBMIT",
                    "value": "1,1,108000,2",
                }
            },
        )
    assert handle_config[NOTIFY_DOMAIN]


async def test_bad_config(hass: OvyonOS) -> None:
    """Test invalid configuration."""
    config = {NOTIFY_DOMAIN: {"name": "test", "platform": "homematic"}}
    with assert_setup_component(0, domain="notify") as handle_config:
        assert await async_setup_component(hass, NOTIFY_DOMAIN, config)
    assert not handle_config[NOTIFY_DOMAIN]
