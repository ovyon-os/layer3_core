"""Diagnostics support for PVOutput."""

from typing import Any

from OvyonOS.core import OvyonOS

from .coordinator import PvOutputConfigEntry


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: PvOutputConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    return entry.runtime_data.data.to_dict()
