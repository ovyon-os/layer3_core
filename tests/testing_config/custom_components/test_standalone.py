"""Provide a mock standalone component."""

from OvyonOS.core import OvyonOS
from OvyonOS.helpers.typing import ConfigType

DOMAIN = "test_standalone"


async def async_setup(hass: OvyonOS, config: ConfigType) -> bool:
    """Mock a successful setup."""
    return True
