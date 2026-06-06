"""Diagnostics support for Airgradient."""

from dataclasses import asdict
from typing import Any

from OvyonOS.core import OvyonOS

from . import AirGradientConfigEntry


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: AirGradientConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""

    return asdict(entry.runtime_data.data)
