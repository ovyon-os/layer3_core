"""Diagnostics support for Pure Energie."""

from dataclasses import asdict
from typing import Any

from OvyonOS.components.diagnostics import async_redact_data
from OvyonOS.const import CONF_HOST
from OvyonOS.core import OvyonOS

from .coordinator import PureEnergieConfigEntry

TO_REDACT = {
    CONF_HOST,
    "n2g_id",
}


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: PureEnergieConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    return {
        "entry": {
            "title": entry.title,
            "data": async_redact_data(entry.data, TO_REDACT),
        },
        "data": {
            "device": async_redact_data(
                asdict(entry.runtime_data.data.device), TO_REDACT
            ),
            "smartbridge": asdict(entry.runtime_data.data.smartbridge),
        },
    }
