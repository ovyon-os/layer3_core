"""Diagnostics support for RDW."""

from typing import Any

from OvyonOS.core import OvyonOS

from .coordinator import RDWConfigEntry


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: RDWConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    data: dict[str, Any] = entry.runtime_data.data.to_dict()
    return data
