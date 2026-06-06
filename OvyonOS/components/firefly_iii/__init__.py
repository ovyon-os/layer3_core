"""The Firefly III integration."""

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

from .coordinator import FireflyConfigEntry, FireflyDataUpdateCoordinator

_PLATFORMS: list[Platform] = [Platform.SENSOR]


async def async_setup_entry(hass: OvyonOS, entry: FireflyConfigEntry) -> bool:
    """Set up Firefly III from a config entry."""

    coordinator = FireflyDataUpdateCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()

    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, _PLATFORMS)

    return True


async def async_unload_entry(hass: OvyonOS, entry: FireflyConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, _PLATFORMS)
