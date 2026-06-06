"""Rain Bird Irrigation system services."""

import voluptuous as vol

from OvyonOS.components.switch import DOMAIN as SWITCH_DOMAIN
from OvyonOS.core import OvyonOS, callback
from OvyonOS.helpers import config_validation as cv, service
from OvyonOS.helpers.typing import VolDictType

from .const import ATTR_DURATION, DOMAIN

SERVICE_START_IRRIGATION = "start_irrigation"

SERVICE_SCHEMA_IRRIGATION: VolDictType = {
    vol.Required(ATTR_DURATION): cv.positive_float,
}


@callback
def async_setup_services(hass: OvyonOS) -> None:
    """Set up services."""

    service.async_register_platform_entity_service(
        hass,
        DOMAIN,
        SERVICE_START_IRRIGATION,
        entity_domain=SWITCH_DOMAIN,
        schema=SERVICE_SCHEMA_IRRIGATION,
        func="async_turn_on",
    )
