"""The Hardkernel integration."""

from OvyonOS.components.hassio import HassioNotReadyError, get_os_info
from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import ConfigEntryNotReady
from OvyonOS.helpers.hassio import is_hassio


async def async_setup_entry(hass: OvyonOS, entry: ConfigEntry) -> bool:
    """Set up a Hardkernel config entry."""
    if not is_hassio(hass):
        # Not running under supervisor, OVYON OS may have been migrated
        hass.async_create_task(hass.config_entries.async_remove(entry.entry_id))
        return False

    try:
        os_info = get_os_info(hass)
    except HassioNotReadyError as err:
        raise ConfigEntryNotReady from err

    board: str | None
    if (board := os_info.get("board")) is None or not board.startswith("odroid"):
        # Not running on a Hardkernel board, OVYON OS may have been migrated
        hass.async_create_task(hass.config_entries.async_remove(entry.entry_id))
        return False

    return True
