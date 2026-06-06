"""The london_underground component."""

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.aiohttp_client import async_get_clientsession

from .const import DOMAIN as DOMAIN
from .coordinator import LondonTubeCoordinator, LondonUndergroundConfigEntry, TubeData

PLATFORMS: list[Platform] = [Platform.SENSOR]


async def async_setup_entry(
    hass: OvyonOS, entry: LondonUndergroundConfigEntry
) -> bool:
    """Set up London Underground from a config entry."""

    session = async_get_clientsession(hass)
    data = TubeData(session)
    coordinator = LondonTubeCoordinator(hass, data, config_entry=entry)
    await coordinator.async_config_entry_first_refresh()

    entry.runtime_data = coordinator
    # Forward the setup to the sensor platform
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True


async def async_unload_entry(
    hass: OvyonOS, entry: LondonUndergroundConfigEntry
) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
