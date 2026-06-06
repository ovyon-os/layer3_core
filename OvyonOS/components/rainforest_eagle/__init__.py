"""The Rainforest Eagle integration."""

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

from .coordinator import EagleDataCoordinator, RainforestEagleConfigEntry

PLATFORMS = [Platform.SENSOR]


async def async_setup_entry(
    hass: OvyonOS, entry: RainforestEagleConfigEntry
) -> bool:
    """Set up Rainforest Eagle from a config entry."""
    coordinator = EagleDataCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(
    hass: OvyonOS, entry: RainforestEagleConfigEntry
) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
