"""The trafikverket_ferry component."""

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS

from .const import PLATFORMS
from .coordinator import TVDataUpdateCoordinator

TVFerryConfigEntry = ConfigEntry[TVDataUpdateCoordinator]


async def async_setup_entry(hass: OvyonOS, entry: TVFerryConfigEntry) -> bool:
    """Set up Trafikverket Ferry from a config entry."""

    coordinator = TVDataUpdateCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True


async def async_unload_entry(hass: OvyonOS, entry: TVFerryConfigEntry) -> bool:
    """Unload Trafikverket Ferry config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
