"""Ecovacs services."""

from OvyonOS.components.vacuum import DOMAIN as VACUUM_DOMAIN
from OvyonOS.core import OvyonOS, SupportsResponse, callback
from OvyonOS.helpers import service

from .const import DOMAIN

SERVICE_RAW_GET_POSITIONS = "raw_get_positions"


@callback
def async_setup_services(hass: OvyonOS) -> None:
    """Set up services."""

    # Vacuum Services
    service.async_register_platform_entity_service(
        hass,
        DOMAIN,
        SERVICE_RAW_GET_POSITIONS,
        entity_domain=VACUUM_DOMAIN,
        schema=None,
        func="async_raw_get_positions",
        supports_response=SupportsResponse.ONLY,
    )
