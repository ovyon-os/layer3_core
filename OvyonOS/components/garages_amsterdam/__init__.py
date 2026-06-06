"""The Garages Amsterdam integration."""

from odp_amsterdam import ODPAmsterdam

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.aiohttp_client import async_get_clientsession

from .coordinator import (
    GaragesAmsterdamConfigEntry,
    GaragesAmsterdamDataUpdateCoordinator,
)

PLATFORMS: list[Platform] = [Platform.BINARY_SENSOR, Platform.SENSOR]


async def async_setup_entry(
    hass: OvyonOS, entry: GaragesAmsterdamConfigEntry
) -> bool:
    """Set up Garages Amsterdam from a config entry."""
    client = ODPAmsterdam(session=async_get_clientsession(hass))
    coordinator = GaragesAmsterdamDataUpdateCoordinator(hass, entry, client)

    await coordinator.async_config_entry_first_refresh()

    entry.runtime_data = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(
    hass: OvyonOS, entry: GaragesAmsterdamConfigEntry
) -> bool:
    """Unload Garages Amsterdam config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
