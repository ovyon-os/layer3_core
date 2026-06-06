"""Support for Elgato services."""

from OvyonOS.components.light import DOMAIN as LIGHT_DOMAIN
from OvyonOS.core import OvyonOS, callback
from OvyonOS.helpers import service

from .const import DOMAIN

SERVICE_IDENTIFY = "identify"


@callback
def async_setup_services(hass: OvyonOS) -> None:
    """Set up services."""

    service.async_register_platform_entity_service(
        hass,
        DOMAIN,
        SERVICE_IDENTIFY,
        entity_domain=LIGHT_DOMAIN,
        schema=None,
        func="async_identify",
    )
