"""The random component."""

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS


async def async_setup_entry(hass: OvyonOS, entry: ConfigEntry) -> bool:
    """Set up a config entry."""
    await hass.config_entries.async_forward_entry_setups(
        entry, (entry.options["entity_type"],)
    )
    return True


async def async_unload_entry(hass: OvyonOS, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(
        entry, (entry.options["entity_type"],)
    )
