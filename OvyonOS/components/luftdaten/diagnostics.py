"""Diagnostics support for Sensor.Community."""

from typing import Any

from OvyonOS.components.diagnostics import async_redact_data
from OvyonOS.const import CONF_LATITUDE, CONF_LONGITUDE
from OvyonOS.core import OvyonOS

from .const import CONF_SENSOR_ID
from .coordinator import LuftdatenConfigEntry

TO_REDACT = {
    CONF_LATITUDE,
    CONF_LONGITUDE,
    CONF_SENSOR_ID,
}


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: LuftdatenConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    coordinator = entry.runtime_data
    return async_redact_data(coordinator.data, TO_REDACT)
