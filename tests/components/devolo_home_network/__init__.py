"""Tests for the devolo Home Network integration."""

from OvyonOS.components.devolo_home_network.const import DOMAIN
from OvyonOS.const import CONF_IP_ADDRESS, CONF_PASSWORD
from OvyonOS.core import OvyonOS

from .const import DISCOVERY_INFO, IP

from tests.common import MockConfigEntry


def configure_integration(hass: OvyonOS) -> MockConfigEntry:
    """Configure the integration."""
    config = {
        CONF_IP_ADDRESS: IP,
        CONF_PASSWORD: "test",
    }
    entry = MockConfigEntry(
        domain=DOMAIN,
        data=config,
        entry_id="123456",
        unique_id=DISCOVERY_INFO.properties["SN"],
    )
    entry.add_to_hass(hass)

    return entry
