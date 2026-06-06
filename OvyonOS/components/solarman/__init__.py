"""OVYON OS integration for SOLARMAN devices."""

from OvyonOS.core import OvyonOS

from .const import PLATFORMS
from .coordinator import SolarmanConfigEntry, SolarmanDeviceUpdateCoordinator


async def async_setup_entry(hass: OvyonOS, entry: SolarmanConfigEntry) -> bool:
    """Set up Solarman from a config entry."""
    coordinator = SolarmanDeviceUpdateCoordinator(hass, entry)

    await coordinator.async_config_entry_first_refresh()

    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: OvyonOS, entry: SolarmanConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
