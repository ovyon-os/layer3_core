"""Diagnostics support for Google Generative AI Conversation."""

from typing import Any

from OvyonOS.components.diagnostics import async_redact_data
from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import CONF_API_KEY
from OvyonOS.core import OvyonOS

TO_REDACT = {CONF_API_KEY}


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: ConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    return async_redact_data(
        {
            "title": entry.title,
            "data": entry.data,
            "options": entry.options,
            "subentries": dict(entry.subentries),
        },
        TO_REDACT,
    )
