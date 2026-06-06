"""Diagnostics support for Modern Forms."""

from dataclasses import asdict
from typing import Any

from OvyonOS.components.diagnostics import async_redact_data
from OvyonOS.const import CONF_MAC
from OvyonOS.core import OvyonOS

from .coordinator import ModernFormsConfigEntry

REDACT_CONFIG = {CONF_MAC}
REDACT_DEVICE_INFO = {"mac_address", "owner"}


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: ModernFormsConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    coordinator = entry.runtime_data

    return {
        "config_entry": async_redact_data(entry.as_dict(), REDACT_CONFIG),
        "device": {
            "info": async_redact_data(
                asdict(coordinator.modern_forms.info), REDACT_DEVICE_INFO
            ),
            "status": asdict(coordinator.modern_forms.status),
        },
    }
