"""Diagnostics support for WMS WebControl pro API integration."""

from typing import Any

from OvyonOS.core import OvyonOS

from . import WebControlProConfigEntry


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: WebControlProConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    return entry.runtime_data.diag()
