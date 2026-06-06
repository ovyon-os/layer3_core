"""Integration for moisture triggers and conditions."""

from OvyonOS.core import OvyonOS
from OvyonOS.helpers import config_validation as cv
from OvyonOS.helpers.typing import ConfigType

DOMAIN = "moisture"
CONFIG_SCHEMA = cv.empty_config_schema(DOMAIN)

__all__ = []


async def async_setup(hass: OvyonOS, config: ConfigType) -> bool:
    """Set up the component."""
    return True
