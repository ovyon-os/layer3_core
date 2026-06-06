"""Integration for Rainforest RAVEn devices."""

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

from .coordinator import RAVEnConfigEntry, RAVEnDataCoordinator

PLATFORMS = (Platform.SENSOR,)


async def async_setup_entry(hass: OvyonOS, entry: RAVEnConfigEntry) -> bool:
    """Set up Rainforest RAVEn device from a config entry."""
    coordinator = RAVEnDataCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: OvyonOS, entry: RAVEnConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
