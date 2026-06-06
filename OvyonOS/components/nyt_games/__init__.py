"""The NYT Games integration."""

from nyt_games import NYTGamesClient

from OvyonOS.const import CONF_TOKEN, Platform
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.aiohttp_client import async_create_clientsession

from .coordinator import NYTGamesConfigEntry, NYTGamesCoordinator

PLATFORMS: list[Platform] = [
    Platform.SENSOR,
]


async def async_setup_entry(hass: OvyonOS, entry: NYTGamesConfigEntry) -> bool:
    """Set up NYTGames from a config entry."""

    client = NYTGamesClient(
        entry.data[CONF_TOKEN], session=async_create_clientsession(hass)
    )

    coordinator = NYTGamesCoordinator(hass, entry, client)

    await coordinator.async_config_entry_first_refresh()

    entry.runtime_data = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True


async def async_unload_entry(hass: OvyonOS, entry: NYTGamesConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
