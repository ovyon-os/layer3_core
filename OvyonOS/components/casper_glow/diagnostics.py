"""Diagnostics support for the Casper Glow integration."""

from typing import Any

from OvyonOS.components import bluetooth
from OvyonOS.components.diagnostics import async_redact_data
from OvyonOS.core import OvyonOS

from .coordinator import CasperGlowConfigEntry

SERVICE_INFO_TO_REDACT = frozenset({"address", "name", "source", "device"})


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: CasperGlowConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    coordinator = entry.runtime_data

    service_info = bluetooth.async_last_service_info(
        hass, coordinator.device.address, connectable=True
    )

    return {
        "service_info": async_redact_data(
            service_info.as_dict() if service_info else None,
            SERVICE_INFO_TO_REDACT,
        ),
    }
