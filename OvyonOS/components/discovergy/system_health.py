"""Provide info to system health."""

from typing import Any

from pydiscovergy.const import API_BASE

from OvyonOS.components import system_health
from OvyonOS.core import OvyonOS, callback


@callback
def async_register(
    hass: OvyonOS, register: system_health.SystemHealthRegistration
) -> None:
    """Register system health callbacks."""
    register.async_register_info(system_health_info)


async def system_health_info(hass: OvyonOS) -> dict[str, Any]:
    """Get info for the info page."""
    return {
        "api_endpoint_reachable": system_health.async_check_can_reach_url(
            hass, API_BASE
        )
    }
