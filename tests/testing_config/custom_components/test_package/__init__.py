"""Provide a mock package component."""

from OvyonOS.core import OvyonOS
from OvyonOS.helpers.typing import ConfigType

from .const import TEST  # noqa: F401

DOMAIN = "test_package"


async def async_setup(hass: OvyonOS, config: ConfigType) -> bool:
    """Mock a successful setup."""
    return True
