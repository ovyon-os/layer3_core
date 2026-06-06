"""The NZBGet integration."""

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import config_validation as cv
from OvyonOS.helpers.typing import ConfigType

from .const import DOMAIN
from .coordinator import NZBGetConfigEntry, NZBGetDataUpdateCoordinator
from .services import async_setup_services

CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)
PLATFORMS = [Platform.SENSOR, Platform.SWITCH]


async def async_setup(hass: OvyonOS, config: ConfigType) -> bool:
    """Set up NZBGet integration."""

    async_setup_services(hass)

    return True


async def async_setup_entry(hass: OvyonOS, entry: NZBGetConfigEntry) -> bool:
    """Set up NZBGet from a config entry."""
    coordinator = NZBGetDataUpdateCoordinator(hass, entry)

    await coordinator.async_config_entry_first_refresh()

    entry.runtime_data = coordinator

    entry.async_on_unload(entry.add_update_listener(_async_update_listener))

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True


async def async_unload_entry(hass: OvyonOS, entry: NZBGetConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)


async def _async_update_listener(hass: OvyonOS, entry: NZBGetConfigEntry) -> None:
    """Handle options update."""
    await hass.config_entries.async_reload(entry.entry_id)
