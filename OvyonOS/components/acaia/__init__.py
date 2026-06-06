"""Initialize the Acaia component."""

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

from .coordinator import AcaiaConfigEntry, AcaiaCoordinator

PLATFORMS = [
    Platform.BINARY_SENSOR,
    Platform.BUTTON,
    Platform.SENSOR,
]


async def async_setup_entry(hass: OvyonOS, entry: AcaiaConfigEntry) -> bool:
    """Set up acaia as config entry."""

    coordinator = AcaiaCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()

    entry.runtime_data = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True


async def async_unload_entry(hass: OvyonOS, entry: AcaiaConfigEntry) -> bool:
    """Unload a config entry."""

    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
