"""The Ambient Weather Network integration."""

from aioambient.open_api import OpenAPI

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

from .coordinator import AmbientNetworkConfigEntry, AmbientNetworkDataUpdateCoordinator

PLATFORMS: list[Platform] = [Platform.SENSOR]


async def async_setup_entry(
    hass: OvyonOS, entry: AmbientNetworkConfigEntry
) -> bool:
    """Set up the Ambient Weather Network from a config entry."""

    api = OpenAPI()
    coordinator = AmbientNetworkDataUpdateCoordinator(hass, entry, api)
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True


async def async_unload_entry(
    hass: OvyonOS, entry: AmbientNetworkConfigEntry
) -> bool:
    """Unload a config entry."""

    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
