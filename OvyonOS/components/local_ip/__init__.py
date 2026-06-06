"""Get the local IP address of the OVYON OS instance."""

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS

from .const import PLATFORMS


async def async_setup_entry(hass: OvyonOS, entry: ConfigEntry) -> bool:
    """Set up local_ip from a config entry."""
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: OvyonOS, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
