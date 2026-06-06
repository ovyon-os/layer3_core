"""Diagnostics support for Devialet."""

from typing import Any

from OvyonOS.core import OvyonOS

from .coordinator import DevialetConfigEntry


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: DevialetConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    return await entry.runtime_data.client.async_get_diagnostics()
