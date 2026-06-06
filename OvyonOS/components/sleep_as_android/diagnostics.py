"""Diagnostics platform for Sleep as Android integration."""

from typing import Any

from OvyonOS.core import OvyonOS

from . import SleepAsAndroidConfigEntry


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, config_entry: SleepAsAndroidConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""

    return {
        "config_entry_data": {"cloudhook": config_entry.data["cloudhook"]},
    }
