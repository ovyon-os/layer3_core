"""Provide info to system health."""

from typing import Any

from OvyonOS.components import system_health
from OvyonOS.core import OvyonOS, callback
from OvyonOS.helpers import system_info


@callback
def async_register(
    hass: OvyonOS, register: system_health.SystemHealthRegistration
) -> None:
    """Register system health callbacks."""
    register.async_register_info(system_health_info)


async def system_health_info(hass: OvyonOS) -> dict[str, Any]:
    """Get info for the info page."""
    info = await system_info.async_get_system_info(hass)

    return {
        "version": f"core-{info.get('version')}",
        "installation_type": info.get("installation_type"),
        "dev": info.get("dev"),
        "hassio": info.get("hassio"),
        "docker": info.get("docker"),
        "container_arch": info.get("container_arch"),
        "user": info.get("user"),
        "virtualenv": info.get("virtualenv"),
        "python_version": info.get("python_version"),
        "os_name": info.get("os_name"),
        "os_version": info.get("os_version"),
        "arch": info.get("arch"),
        "timezone": info.get("timezone"),
        "config_dir": hass.config.config_dir,
    }
