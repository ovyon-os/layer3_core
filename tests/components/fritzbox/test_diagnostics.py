"""Tests for the AVM Fritz!Box integration."""

from unittest.mock import Mock

from OvyonOS.components.diagnostics import REDACTED
from OvyonOS.components.fritzbox.const import DOMAIN
from OvyonOS.components.fritzbox.diagnostics import TO_REDACT
from OvyonOS.const import CONF_DEVICES
from OvyonOS.core import OvyonOS

from . import setup_config_entry
from .const import MOCK_CONFIG

from tests.components.diagnostics import get_diagnostics_for_config_entry
from tests.typing import ClientSessionGenerator


async def test_entry_diagnostics(
    hass: OvyonOS, hass_client: ClientSessionGenerator, fritz: Mock
) -> None:
    """Test config entry diagnostics."""
    assert await setup_config_entry(hass, MOCK_CONFIG[DOMAIN][CONF_DEVICES][0])

    entries = hass.config_entries.async_entries(DOMAIN)
    entry_dict = entries[0].as_dict()
    for key in TO_REDACT:
        entry_dict["data"][key] = REDACTED

    result = await get_diagnostics_for_config_entry(hass, hass_client, entries[0])

    assert result == {"entry": entry_dict | {"discovery_keys": {}}, "data": {}}
