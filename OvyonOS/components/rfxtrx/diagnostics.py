"""Diagnostics support for RFXCOM RFXtrx."""

from typing import Any

from OvyonOS.components.diagnostics import async_redact_data
from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS

TO_REDACT = {"host"}


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: ConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    return {
        "entry": async_redact_data(entry.as_dict(), TO_REDACT),
    }
