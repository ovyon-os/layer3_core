"""The SensorPush Cloud integration."""

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

from .coordinator import SensorPushCloudConfigEntry, SensorPushCloudCoordinator

PLATFORMS: list[Platform] = [Platform.SENSOR]


async def async_setup_entry(
    hass: OvyonOS, entry: SensorPushCloudConfigEntry
) -> bool:
    """Set up SensorPush Cloud from a config entry."""
    coordinator = SensorPushCloudCoordinator(hass, entry)
    entry.runtime_data = coordinator
    await coordinator.async_config_entry_first_refresh()
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(
    hass: OvyonOS, entry: SensorPushCloudConfigEntry
) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
