"""The qnap component."""

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

from .coordinator import QnapConfigEntry, QnapCoordinator

PLATFORMS: list[Platform] = [
    Platform.SENSOR,
]


async def async_setup_entry(hass: OvyonOS, config_entry: QnapConfigEntry) -> bool:
    """Set the config entry up."""
    coordinator = QnapCoordinator(hass, config_entry)
    await coordinator.async_config_entry_first_refresh()
    config_entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(config_entry, PLATFORMS)
    return True


async def async_unload_entry(
    hass: OvyonOS, config_entry: QnapConfigEntry
) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(config_entry, PLATFORMS)
