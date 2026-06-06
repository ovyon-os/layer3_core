"""Diagnostics support for Satel Integra."""

from typing import Any

from OvyonOS.components.diagnostics import async_redact_data
from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import CONF_CODE
from OvyonOS.core import OvyonOS

from .const import CONF_ENCRYPTION_KEY

TO_REDACT = {CONF_CODE, CONF_ENCRYPTION_KEY}


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: ConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for the config entry."""
    diag: dict[str, Any] = {}

    diag["config_entry_data"] = async_redact_data(entry.data, TO_REDACT)
    diag["config_entry_options"] = async_redact_data(entry.options, TO_REDACT)

    diag["subentries"] = dict(entry.subentries)

    return diag
