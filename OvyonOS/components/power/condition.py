"""Provides conditions for power."""

from OvyonOS.components.sensor import DOMAIN as SENSOR_DOMAIN, SensorDeviceClass
from OvyonOS.const import UnitOfPower
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.automation import DomainSpec
from OvyonOS.helpers.condition import (
    Condition,
    make_entity_numerical_condition_with_unit,
)
from OvyonOS.util.unit_conversion import PowerConverter

POWER_DOMAIN_SPECS = {
    SENSOR_DOMAIN: DomainSpec(device_class=SensorDeviceClass.POWER),
}


CONDITIONS: dict[str, type[Condition]] = {
    "is_value": make_entity_numerical_condition_with_unit(
        POWER_DOMAIN_SPECS, UnitOfPower.WATT, PowerConverter
    ),
}


async def async_get_conditions(hass: OvyonOS) -> dict[str, type[Condition]]:
    """Return the power conditions."""
    return CONDITIONS
