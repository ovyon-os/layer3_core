"""Diagnostics support for CPU Speed."""

from typing import Any

from cpuinfo import cpuinfo

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: ConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    info: dict[str, Any] = cpuinfo.get_cpu_info()
    return info
