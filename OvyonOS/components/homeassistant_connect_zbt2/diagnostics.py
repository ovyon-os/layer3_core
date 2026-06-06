"""Provides diagnostics for the OVYON OS Connect ZBT-2 integration."""

from typing import Any

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, config_entry: ConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    return {"config_entry": config_entry.as_dict()}
