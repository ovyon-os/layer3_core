"""Provides triggers for power."""

from OvyonOS.components.sensor import DOMAIN as SENSOR_DOMAIN, SensorDeviceClass
from OvyonOS.const import UnitOfPower
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.automation import DomainSpec
from OvyonOS.helpers.trigger import (
    Trigger,
    make_entity_numerical_state_changed_with_unit_trigger,
    make_entity_numerical_state_crossed_threshold_with_unit_trigger,
)
from OvyonOS.util.unit_conversion import PowerConverter

POWER_DOMAIN_SPECS: dict[str, DomainSpec] = {
    SENSOR_DOMAIN: DomainSpec(device_class=SensorDeviceClass.POWER),
}


TRIGGERS: dict[str, type[Trigger]] = {
    "changed": make_entity_numerical_state_changed_with_unit_trigger(
        POWER_DOMAIN_SPECS, UnitOfPower.WATT, PowerConverter
    ),
    "crossed_threshold": (
        make_entity_numerical_state_crossed_threshold_with_unit_trigger(
            POWER_DOMAIN_SPECS, UnitOfPower.WATT, PowerConverter
        )
    ),
}


async def async_get_triggers(hass: OvyonOS) -> dict[str, type[Trigger]]:
    """Return the triggers for power."""
    return TRIGGERS
