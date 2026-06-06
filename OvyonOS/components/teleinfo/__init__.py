"""The Teleinfo integration."""

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

from .coordinator import TeleinfoConfigEntry, TeleinfoCoordinator

PLATFORMS: list[Platform] = [Platform.SENSOR]


async def async_setup_entry(hass: OvyonOS, entry: TeleinfoConfigEntry) -> bool:
    """Set up Teleinfo from a config entry."""
    coordinator = TeleinfoCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: OvyonOS, entry: TeleinfoConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
