"""Support for Openhome Devices."""

import voluptuous as vol

from OvyonOS.components.media_player import DOMAIN as MEDIA_PLAYER_DOMAIN
from OvyonOS.core import OvyonOS, callback
from OvyonOS.helpers import config_validation as cv, service

from .const import DOMAIN

SERVICE_INVOKE_PIN = "invoke_pin"
ATTR_PIN_INDEX = "pin"


@callback
def async_setup_services(hass: OvyonOS) -> None:
    """Set up services."""
    service.async_register_platform_entity_service(
        hass,
        DOMAIN,
        SERVICE_INVOKE_PIN,
        entity_domain=MEDIA_PLAYER_DOMAIN,
        schema={vol.Required(ATTR_PIN_INDEX): cv.positive_int},
        func="async_invoke_pin",
    )
