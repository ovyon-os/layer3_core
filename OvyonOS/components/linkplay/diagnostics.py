"""Diagnostics support for Linkplay."""

from typing import Any

from OvyonOS.core import OvyonOS

from . import LinkPlayConfigEntry


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: LinkPlayConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    data = entry.runtime_data
    return {"device_info": data.bridge.to_dict()}
