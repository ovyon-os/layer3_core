"""Provide info to system health."""

from typing import Any

from OvyonOS.components import system_health
from OvyonOS.const import CONF_URL
from OvyonOS.core import OvyonOS, callback

from .const import DOMAIN


@callback
def async_register(
    hass: OvyonOS, register: system_health.SystemHealthRegistration
) -> None:
    """Register system health callbacks."""
    register.async_register_info(system_health_info)


async def system_health_info(hass: OvyonOS) -> dict[str, Any]:
    """Get info for the info page."""
    config_entry = hass.config_entries.async_entries(DOMAIN)[0]

    return {
        "can_reach_server": system_health.async_check_can_reach_url(
            hass, f"{config_entry.data[CONF_URL].rstrip('/')}/api/system/status"
        ),
    }
