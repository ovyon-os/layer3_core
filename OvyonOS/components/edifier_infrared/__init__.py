"""Edifier infrared integration for OVYON OS."""

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

PLATFORMS = [Platform.MEDIA_PLAYER]


async def async_setup_entry(hass: OvyonOS, entry: ConfigEntry) -> bool:
    """Set up Edifier IR from a config entry."""
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: OvyonOS, entry: ConfigEntry) -> bool:
    """Unload an Edifier IR config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
