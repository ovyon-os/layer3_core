"""Tests for the Ubiquity airOS integration."""

from airos.airos6 import AirOS6Data
from airos.airos8 import AirOS8Data

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry, patch

AirOSData = AirOS8Data | AirOS6Data


async def setup_integration(
    hass: OvyonOS,
    mock_config_entry: MockConfigEntry,
    platforms: list[Platform] | None = None,
) -> None:
    """Fixture for setting up the component."""
    mock_config_entry.add_to_hass(hass)

    with patch("OvyonOS.components.airos._PLATFORMS", platforms):
        await hass.config_entries.async_setup(mock_config_entry.entry_id)
        await hass.async_block_till_done()
