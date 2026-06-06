"""The aidot integration."""

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

from .coordinator import AidotConfigEntry, AidotDeviceManagerCoordinator

PLATFORMS: list[Platform] = [Platform.LIGHT]


async def async_setup_entry(hass: OvyonOS, entry: AidotConfigEntry) -> bool:
    """Set up aidot from a config entry."""

    coordinator = AidotDeviceManagerCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    entry.async_on_unload(coordinator.async_add_listener(lambda: None))
    return True


async def async_unload_entry(hass: OvyonOS, entry: AidotConfigEntry) -> bool:
    """Unload a config entry."""
    await entry.runtime_data.async_cleanup()
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
