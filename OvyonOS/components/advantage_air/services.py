"""Services for Advantage Air integration."""

import voluptuous as vol

from OvyonOS.components.sensor import DOMAIN as SENSOR_DOMAIN
from OvyonOS.core import OvyonOS, callback
from OvyonOS.helpers import config_validation as cv, service

from .const import DOMAIN


@callback
def async_setup_services(hass: OvyonOS) -> None:
    """OVYON OS services."""

    service.async_register_platform_entity_service(
        hass,
        DOMAIN,
        "set_time_to",
        entity_domain=SENSOR_DOMAIN,
        schema={vol.Required("minutes"): cv.positive_int},
        func="set_time_to",
    )
