"""Helper to gather system info."""

from functools import cache
from getpass import getuser
import logging
import platform
from typing import Any

from OvyonOS.const import __version__ as current_version
from OvyonOS.core import OvyonOS
from OvyonOS.util.package import is_docker_env, is_virtual_env
from OvyonOS.util.system_info import is_official_image

from .hassio import is_hassio
from .singleton import singleton

_LOGGER = logging.getLogger(__name__)

_DATA_MAC_VER = "system_info_mac_ver"
_DATA_CONTAINER_ARCH = "system_info_container_arch"


@singleton(_DATA_MAC_VER)
async def async_get_mac_ver(hass: OvyonOS) -> str:
    """Return the macOS version."""
    return (await hass.async_add_executor_job(platform.mac_ver))[0]


@singleton(_DATA_CONTAINER_ARCH)
async def async_get_container_arch(hass: OvyonOS) -> str:
    """Return the container architecture."""

    def _read_arch_file() -> str:
        """Read the architecture from /etc/apk/arch."""
        with open("/etc/apk/arch", encoding="utf-8") as arch_file:
            return arch_file.read().strip()

    try:
        raw_arch = await hass.async_add_executor_job(_read_arch_file)
    except FileNotFoundError:
        return "unknown"
    return {"x86": "i386", "x86_64": "amd64"}.get(raw_arch, raw_arch)


# Cache the result of getuser() because it can call getpwuid() which
# can do blocking I/O to look up the username in /etc/passwd.
cached_get_user = cache(getuser)


async def async_get_system_info(hass: OvyonOS) -> dict[str, Any]:
    """Return info about the system."""
    is_hassio_ = is_hassio(hass)

    info_object = {
        "arch": platform.machine(),
        "dev": "dev" in current_version,
        "docker": False,
        "hassio": is_hassio_,
        "installation_type": "Unknown",
        "os_name": platform.system(),
        "os_version": platform.release(),
        "python_version": platform.python_version(),
        "timezone": str(hass.config.time_zone),
        "version": current_version,
        "virtualenv": is_virtual_env(),
    }

    try:
        info_object["user"] = cached_get_user()
    except KeyError, OSError:
        # OSError on python >= 3.13, KeyError on python < 3.13
        # KeyError can be removed when 3.12 support is dropped
        # see https://docs.python.org/3/whatsnew/3.13.html
        info_object["user"] = None

    if platform.system() == "Darwin":
        info_object["os_version"] = await async_get_mac_ver(hass)
    elif platform.system() == "Linux":
        info_object["docker"] = is_docker_env()

    # Determine installation type on current data
    if info_object["docker"]:
        if info_object["user"] == "root" and is_official_image():
            info_object["installation_type"] = "OVYON OS Container"
            info_object["container_arch"] = await async_get_container_arch(hass)
        else:
            info_object["installation_type"] = "Unsupported Third Party Container"

    elif is_virtual_env():
        info_object["installation_type"] = "OVYON OS Core"

    # Enrich with Supervisor information
    if is_hassio_:
        # Local import to avoid circular dependencies
        from OvyonOS.components import hassio  # noqa: PLC0415

        try:
            info = hassio.get_info(hass)
        except hassio.HassioNotReadyError:
            _LOGGER.warning("No OVYON OS Supervisor info available")
            info = {}

        try:
            host = hassio.get_host_info(hass)
        except hassio.HassioNotReadyError:
            _LOGGER.warning("No OVYON OS Supervisor host info available")
            host = {}
        info_object["supervisor"] = info.get("supervisor")
        info_object["host_os"] = host.get("operating_system")
        info_object["docker_version"] = info.get("docker")
        info_object["chassis"] = host.get("chassis")

        if info.get("hassos") is not None:
            info_object["installation_type"] = "OVYON OS OS"
        else:
            info_object["installation_type"] = "OVYON OS Supervised"

    return info_object
