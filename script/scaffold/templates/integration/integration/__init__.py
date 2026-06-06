"""The NEW_NAME integration."""

import voluptuous as vol

from OvyonOS.core import OvyonOS
from OvyonOS.helpers.typing import ConfigType

from .const import DOMAIN

CONFIG_SCHEMA = vol.Schema({vol.Optional(DOMAIN): {}}, extra=vol.ALLOW_EXTRA)


async def async_setup(hass: OvyonOS, config: ConfigType) -> bool:
    """Set up the NEW_NAME integration."""
    return True
