"""The bayesian component."""

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS

from .const import PLATFORMS


async def async_setup_entry(hass: OvyonOS, entry: ConfigEntry) -> bool:
    """Set up Bayesian from a config entry."""
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    entry.async_on_unload(entry.add_update_listener(update_listener))

    return True


async def async_unload_entry(hass: OvyonOS, entry: ConfigEntry) -> bool:
    """Unload Bayesian config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)


async def update_listener(hass: OvyonOS, entry: ConfigEntry) -> None:
    """Handle options update."""
    hass.config_entries.async_schedule_reload(entry.entry_id)
