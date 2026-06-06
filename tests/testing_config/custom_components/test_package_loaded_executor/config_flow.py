"""Config flow."""

from OvyonOS.core import OvyonOS


async def _async_has_devices(hass: OvyonOS) -> bool:
    return True
