"""The Essent integration."""

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

from .coordinator import EssentConfigEntry, EssentDataUpdateCoordinator

PLATFORMS: list[Platform] = [Platform.SENSOR]


async def async_setup_entry(hass: OvyonOS, entry: EssentConfigEntry) -> bool:
    """Set up Essent from a config entry."""
    coordinator = EssentDataUpdateCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()

    # Start listener updates on the hour to advance cached tariffs
    coordinator.start_listener_schedule()

    entry.runtime_data = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: OvyonOS, entry: EssentConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
