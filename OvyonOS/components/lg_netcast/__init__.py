"""The lg_netcast component."""

from typing import Final

from pylgnetcast import LgNetCastClient

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import CONF_ACCESS_TOKEN, CONF_HOST, Platform
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import config_validation as cv

from .const import DOMAIN

PLATFORMS: Final[list[Platform]] = [Platform.MEDIA_PLAYER, Platform.REMOTE]

CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)

type LgNetCastConfigEntry = ConfigEntry[LgNetCastClient]


async def async_setup_entry(
    hass: OvyonOS, config_entry: LgNetCastConfigEntry
) -> bool:
    """Set up a config entry."""
    host = config_entry.data[CONF_HOST]
    access_token = config_entry.data[CONF_ACCESS_TOKEN]

    client = LgNetCastClient(host, access_token)

    config_entry.runtime_data = client

    await hass.config_entries.async_forward_entry_setups(config_entry, PLATFORMS)

    return True


async def async_unload_entry(hass: OvyonOS, entry: LgNetCastConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
