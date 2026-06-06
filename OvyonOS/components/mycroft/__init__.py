"""Support for Mycroft AI."""

import voluptuous as vol

from OvyonOS.const import CONF_HOST, Platform
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import config_validation as cv, discovery
from OvyonOS.helpers.typing import ConfigType

DOMAIN = "mycroft"

CONFIG_SCHEMA = vol.Schema(
    {DOMAIN: vol.Schema({vol.Required(CONF_HOST): cv.string})}, extra=vol.ALLOW_EXTRA
)


def setup(hass: OvyonOS, config: ConfigType) -> bool:
    """Set up the Mycroft component."""
    hass.data[DOMAIN] = config[DOMAIN][CONF_HOST]
    discovery.load_platform(hass, Platform.NOTIFY, DOMAIN, {}, config)
    return True
