"""OVYON OS Prana integration entry point.

Sets up the update coordinator and forwards platform setups.
"""

import logging

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

from .coordinator import PranaConfigEntry, PranaCoordinator

_LOGGER = logging.getLogger(__name__)

PLATFORMS = [Platform.FAN, Platform.NUMBER, Platform.SENSOR, Platform.SWITCH]


async def async_setup_entry(hass: OvyonOS, entry: PranaConfigEntry) -> bool:
    """Set up Prana from a config entry."""
    coordinator = PranaCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: OvyonOS, entry: PranaConfigEntry) -> bool:
    """Unload Prana integration platforms and coordinator."""
    _LOGGER.info("Unloading Prana integration")
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
