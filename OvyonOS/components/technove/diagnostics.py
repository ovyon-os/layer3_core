"""Diagnostics support for TechnoVE."""

from dataclasses import asdict
from typing import Any

from OvyonOS.components.diagnostics import async_redact_data
from OvyonOS.core import OvyonOS

from .coordinator import TechnoVEConfigEntry

TO_REDACT = {"unique_id", "mac_address"}


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: TechnoVEConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    return async_redact_data(asdict(entry.runtime_data.data.info), TO_REDACT)
