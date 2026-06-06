"""MediaPlayer platform for Roon integration."""

import voluptuous as vol

from OvyonOS.components.media_player import DOMAIN as MEDIA_PLAYER_DOMAIN
from OvyonOS.core import OvyonOS, callback
from OvyonOS.helpers import config_validation as cv, service

from .const import DOMAIN

SERVICE_TRANSFER = "transfer"

ATTR_TRANSFER = "transfer_id"


@callback
def async_setup_services(hass: OvyonOS) -> None:
    """Set up services."""
    service.async_register_platform_entity_service(
        hass,
        DOMAIN,
        SERVICE_TRANSFER,
        entity_domain=MEDIA_PLAYER_DOMAIN,
        schema={vol.Required(ATTR_TRANSFER): cv.entity_id},
        func="async_transfer",
    )
