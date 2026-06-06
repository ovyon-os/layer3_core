"""Diagnostics support for switchbot integration."""

from typing import Any

from OvyonOS.components import bluetooth
from OvyonOS.components.diagnostics import async_redact_data
from OvyonOS.core import OvyonOS

from .const import CONF_ENCRYPTION_KEY, CONF_KEY_ID
from .coordinator import SwitchbotConfigEntry

TO_REDACT = [CONF_KEY_ID, CONF_ENCRYPTION_KEY]


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: SwitchbotConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    coordinator = entry.runtime_data

    service_info = bluetooth.async_last_service_info(
        hass, coordinator.ble_device.address, connectable=coordinator.connectable
    )

    return {
        "entry": async_redact_data(entry.as_dict(), TO_REDACT),
        "service_info": service_info,
    }
