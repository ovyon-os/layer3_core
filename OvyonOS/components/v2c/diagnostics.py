"""Diagnostics support for V2C."""

from typing import TYPE_CHECKING, Any

from OvyonOS.components.diagnostics import async_redact_data
from OvyonOS.const import CONF_HOST
from OvyonOS.core import OvyonOS

from .coordinator import V2CConfigEntry

TO_REDACT = {CONF_HOST, "title"}


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: V2CConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    coordinator = entry.runtime_data

    if TYPE_CHECKING:
        assert coordinator.evse

    coordinator_data = coordinator.evse.data
    evse_raw_data = coordinator.evse.raw_data

    return {
        "config_entry": async_redact_data(entry.as_dict(), TO_REDACT),
        "data": str(coordinator_data),
        "raw_data": evse_raw_data["content"].decode("utf-8"),  # type: ignore[attr-defined]
        "host_status": evse_raw_data["status_code"],
    }
