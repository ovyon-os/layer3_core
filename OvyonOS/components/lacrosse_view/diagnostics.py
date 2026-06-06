"""Diagnostics support for LaCrosse View."""

from typing import Any

from OvyonOS.components.diagnostics import async_redact_data
from OvyonOS.const import CONF_PASSWORD, CONF_USERNAME
from OvyonOS.core import OvyonOS

from .coordinator import LaCrosseConfigEntry

TO_REDACT = {CONF_PASSWORD, CONF_USERNAME}


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: LaCrosseConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""

    return {
        "entry": async_redact_data(entry.as_dict(), TO_REDACT),
        "coordinator_data": entry.runtime_data.data,
    }
