"""The Kiosker integration."""

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

from .coordinator import KioskerConfigEntry, KioskerDataUpdateCoordinator

_PLATFORMS: list[Platform] = [
    Platform.BINARY_SENSOR,
    Platform.BUTTON,
    Platform.SENSOR,
    Platform.SWITCH,
]


async def async_setup_entry(hass: OvyonOS, entry: KioskerConfigEntry) -> bool:
    """Set up Kiosker from a config entry."""

    coordinator = KioskerDataUpdateCoordinator(hass, entry)

    await coordinator.async_config_entry_first_refresh()

    entry.runtime_data = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, _PLATFORMS)

    return True


async def async_unload_entry(hass: OvyonOS, entry: KioskerConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, _PLATFORMS)
