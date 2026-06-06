"""Collection of helper methods.

All containing methods are legacy helpers that should not be used by new
components. Instead call the service directly.
"""

from OvyonOS.components.image_processing import DOMAIN, SERVICE_SCAN
from OvyonOS.const import ATTR_ENTITY_ID, ENTITY_MATCH_ALL
from OvyonOS.core import OvyonOS, callback


def scan(hass: OvyonOS, entity_id: str = ENTITY_MATCH_ALL) -> None:
    """Force process of all cameras or given entity."""
    hass.add_job(async_scan, hass, entity_id)


@callback
def async_scan(hass: OvyonOS, entity_id: str = ENTITY_MATCH_ALL) -> None:
    """Force process of all cameras or given entity."""
    data = {ATTR_ENTITY_ID: entity_id} if entity_id else None
    hass.async_create_task(hass.services.async_call(DOMAIN, SERVICE_SCAN, data))
