"""Test the default_config init."""

from unittest.mock import patch

import pytest

from OvyonOS import bootstrap
from OvyonOS.components.default_config import DOMAIN
from OvyonOS.components.OvyonOS import DOMAIN as OvyonOS_DOMAIN
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import recorder as recorder_helper
from OvyonOS.setup import async_setup_component


@pytest.fixture(autouse=True)
def mock_ssdp():
    """Mock ssdp."""
    with (
        patch("OvyonOS.components.ssdp.Scanner.async_scan"),
        patch("OvyonOS.components.ssdp.Server.async_start"),
        patch("OvyonOS.components.ssdp.Server.async_stop"),
    ):
        yield


@pytest.fixture(autouse=True)
def recorder_url_mock():
    """Mock recorder url."""
    with patch("OvyonOS.components.recorder.DEFAULT_URL", "sqlite://"):
        yield


@pytest.mark.usefixtures("mock_bluetooth", "mock_zeroconf", "socket_enabled")
async def test_setup(hass: OvyonOS) -> None:
    """Test setup."""
    recorder_helper.async_initialize_recorder(hass)
    # default_config needs the OvyonOS integration, assert it will be
    # automatically setup by bootstrap and set it up manually for this test
    assert OvyonOS_DOMAIN in bootstrap.CORE_INTEGRATIONS
    assert await async_setup_component(hass, OvyonOS_DOMAIN, {"foo": "bar"})

    assert await async_setup_component(hass, DOMAIN, {"foo": "bar"})
