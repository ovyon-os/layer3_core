"""Diagnostics support for Proxmox VE."""

from dataclasses import asdict
from typing import Any

from OvyonOS.components.diagnostics import async_redact_data
from OvyonOS.const import CONF_HOST, CONF_PASSWORD, CONF_USERNAME
from OvyonOS.core import OvyonOS

from . import ProxmoxConfigEntry
from .const import CONF_TOKEN_SECRET, CONF_USER

TO_REDACT = [CONF_USERNAME, CONF_PASSWORD, CONF_HOST, CONF_TOKEN_SECRET, CONF_USER]


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, config_entry: ProxmoxConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a Proxmox VE config entry."""

    return {
        "config_entry": async_redact_data(config_entry.as_dict(), TO_REDACT),
        "devices": {
            node: asdict(node_data)
            for node, node_data in config_entry.runtime_data.data.items()
        },
    }
