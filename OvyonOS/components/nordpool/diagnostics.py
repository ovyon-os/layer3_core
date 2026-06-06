"""Diagnostics support for Nord Pool."""

from typing import Any

from OvyonOS.core import OvyonOS

from . import NordPoolConfigEntry


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: NordPoolConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for Nord Pool config entry."""
    return {"raw": entry.runtime_data.data.raw}
