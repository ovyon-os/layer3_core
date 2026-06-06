"""Diagnostics support for 1-Wire."""

from dataclasses import asdict
from typing import Any

from OvyonOS.components.diagnostics import async_redact_data
from OvyonOS.const import CONF_HOST
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import device_registry as dr

from .onewirehub import OneWireConfigEntry

TO_REDACT = {CONF_HOST}


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: OneWireConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    onewire_hub = entry.runtime_data

    return {
        "entry": {
            "title": entry.title,
            "data": async_redact_data(entry.data, TO_REDACT),
            "options": {**entry.options},
        },
        "devices": [asdict(device_details) for device_details in onewire_hub.devices],
    }


async def async_get_device_diagnostics(
    hass: OvyonOS, entry: OneWireConfigEntry, device_entry: dr.DeviceEntry
) -> dict[str, Any]:
    """Return diagnostics for a device."""

    onewire_hub = entry.runtime_data

    return {
        "entry": {
            "title": entry.title,
            "data": async_redact_data(entry.data, TO_REDACT),
            "options": {**entry.options},
        },
        "device": asdict(
            next(
                device_details
                for device_details in onewire_hub.devices
                if device_details.id[3:] == device_entry.serial_number
            )
        ),
    }
