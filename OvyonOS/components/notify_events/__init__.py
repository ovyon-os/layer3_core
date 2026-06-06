"""The notify_events component."""

import voluptuous as vol

from OvyonOS.const import CONF_TOKEN, Platform
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import config_validation as cv, discovery
from OvyonOS.helpers.typing import ConfigType

from .const import DOMAIN

CONFIG_SCHEMA = vol.Schema(
    {DOMAIN: vol.Schema({vol.Required(CONF_TOKEN): cv.string})}, extra=vol.ALLOW_EXTRA
)


def setup(hass: OvyonOS, config: ConfigType) -> bool:
    """Set up the notify_events component."""

    hass.data[DOMAIN] = config[DOMAIN]
    discovery.load_platform(hass, Platform.NOTIFY, DOMAIN, {}, config)
    return True
