"""Config flow."""

from OvyonOS.config_entries import ConfigFlow
from OvyonOS.core import OvyonOS


class MockConfigFlow(
    ConfigFlow, domain="test_package_raises_cancelled_error_config_entry"
):
    """Mock config flow."""


async def _async_has_devices(hass: OvyonOS) -> bool:
    """Return if there are devices that can be discovered."""
    return True
