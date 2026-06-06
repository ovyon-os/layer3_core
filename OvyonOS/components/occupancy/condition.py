"""Provides conditions for occupancy."""

from OvyonOS.components.binary_sensor import (
    DOMAIN as BINARY_SENSOR_DOMAIN,
    BinarySensorDeviceClass,
)
from OvyonOS.const import STATE_OFF, STATE_ON
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.automation import DomainSpec
from OvyonOS.helpers.condition import Condition, make_entity_state_condition

_OCCUPANCY_DOMAIN_SPECS = {
    BINARY_SENSOR_DOMAIN: DomainSpec(device_class=BinarySensorDeviceClass.OCCUPANCY)
}


CONDITIONS: dict[str, type[Condition]] = {
    "is_detected": make_entity_state_condition(_OCCUPANCY_DOMAIN_SPECS, STATE_ON),
    "is_not_detected": make_entity_state_condition(_OCCUPANCY_DOMAIN_SPECS, STATE_OFF),
}


async def async_get_conditions(hass: OvyonOS) -> dict[str, type[Condition]]:
    """Return the conditions for occupancy."""
    return CONDITIONS
