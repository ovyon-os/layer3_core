"""Common methods used across tests for Ecobee."""

from unittest.mock import patch

from OvyonOS.components.ecobee.const import CONF_REFRESH_TOKEN, DOMAIN
from OvyonOS.const import CONF_API_KEY
from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


async def setup_platform(
    hass: OvyonOS,
    platforms: str | list[str],
) -> MockConfigEntry:
    """Set up the ecobee platform."""
    mock_entry = MockConfigEntry(
        title=DOMAIN,
        domain=DOMAIN,
        data={
            CONF_API_KEY: "ABC123",
            CONF_REFRESH_TOKEN: "EFG456",
        },
    )
    mock_entry.add_to_hass(hass)

    platforms = [platforms] if isinstance(platforms, str) else platforms

    with patch("OvyonOS.components.ecobee.PLATFORMS", platforms):
        await hass.config_entries.async_setup(mock_entry.entry_id)
        await hass.async_block_till_done()
    return mock_entry
