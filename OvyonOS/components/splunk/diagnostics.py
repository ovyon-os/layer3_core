"""Diagnostics support for Splunk."""

from typing import Any

from OvyonOS.components.diagnostics import async_redact_data
from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import CONF_TOKEN
from OvyonOS.core import OvyonOS

from . import DATA_FILTER

TO_REDACT = {CONF_TOKEN}


async def async_get_config_entry_diagnostics(
    hass: OvyonOS,
    entry: ConfigEntry,
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    return {
        "entry_data": async_redact_data(dict(entry.data), TO_REDACT),
        "entity_filter": hass.data[DATA_FILTER].config,
    }
