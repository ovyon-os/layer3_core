"""The Dune HD component."""

from typing import Final

from pdunehd import DuneHDPlayer

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import CONF_HOST, Platform
from OvyonOS.core import OvyonOS

PLATFORMS: Final[list[Platform]] = [Platform.MEDIA_PLAYER]


type DuneHDConfigEntry = ConfigEntry[DuneHDPlayer]


async def async_setup_entry(hass: OvyonOS, entry: DuneHDConfigEntry) -> bool:
    """Set up a config entry."""
    entry.runtime_data = DuneHDPlayer(entry.data[CONF_HOST])

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True


async def async_unload_entry(hass: OvyonOS, entry: DuneHDConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
