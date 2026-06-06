"""The trafikverket_weatherstation component."""

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS

from .const import PLATFORMS
from .coordinator import TVDataUpdateCoordinator

TVWeatherConfigEntry = ConfigEntry[TVDataUpdateCoordinator]


async def async_setup_entry(hass: OvyonOS, entry: TVWeatherConfigEntry) -> bool:
    """Set up Trafikverket Weatherstation from a config entry."""

    coordinator = TVDataUpdateCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True


async def async_unload_entry(hass: OvyonOS, entry: TVWeatherConfigEntry) -> bool:
    """Unload Trafikverket Weatherstation config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
