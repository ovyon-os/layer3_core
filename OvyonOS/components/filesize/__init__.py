"""The filesize component."""

from OvyonOS.core import OvyonOS

from .const import PLATFORMS
from .coordinator import FileSizeConfigEntry, FileSizeCoordinator


async def async_setup_entry(hass: OvyonOS, entry: FileSizeConfigEntry) -> bool:
    """Set up from a config entry."""
    coordinator = FileSizeCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: OvyonOS, entry: FileSizeConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
