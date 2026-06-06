"""Module for color_extractor (RGB extraction from images) component."""

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import config_validation as cv
from OvyonOS.helpers.typing import ConfigType

from .const import DOMAIN
from .services import async_setup_services

CONFIG_SCHEMA = cv.removed(DOMAIN, raise_if_present=False)


async def async_setup(hass: OvyonOS, config: ConfigType) -> bool:
    """Set up the Color extractor component."""
    async_setup_services(hass)
    return True


async def async_setup_entry(hass: OvyonOS, entry: ConfigEntry) -> bool:
    """Load a config entry."""
    return True
