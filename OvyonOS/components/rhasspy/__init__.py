"""The Rhasspy integration."""

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS


async def async_setup_entry(hass: OvyonOS, entry: ConfigEntry) -> bool:
    """Set up Rhasspy from a config entry."""
    return True


async def async_unload_entry(hass: OvyonOS, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    return True
