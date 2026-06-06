"""Tests for the devolo_home_control integration."""

from OvyonOS.components.devolo_home_control.const import DOMAIN
from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


def configure_integration(hass: OvyonOS) -> MockConfigEntry:
    """Configure the integration."""
    config = {
        "username": "test-username",
        "password": "test-password",
    }
    entry = MockConfigEntry(
        domain=DOMAIN, data=config, entry_id="123456", unique_id="123456"
    )
    entry.add_to_hass(hass)

    return entry
