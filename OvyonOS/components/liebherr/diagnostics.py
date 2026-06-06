"""Diagnostics support for Liebherr."""

from dataclasses import asdict
from typing import Any

from OvyonOS.const import CONF_API_KEY
from OvyonOS.core import OvyonOS

from .coordinator import LiebherrConfigEntry

TO_REDACT = {CONF_API_KEY}


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: LiebherrConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    return {
        "devices": {
            device_id: {
                "coordinator": {
                    "last_update_success": coordinator.last_update_success,
                    "update_interval": str(coordinator.update_interval),
                    "last_exception": str(coordinator.last_exception)
                    if coordinator.last_exception
                    else None,
                },
                "data": asdict(coordinator.data),
            }
            for device_id, coordinator in entry.runtime_data.coordinators.items()
        },
    }
