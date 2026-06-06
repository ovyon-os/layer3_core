"""Provides conditions for windows."""

from OvyonOS.components.binary_sensor import (
    DOMAIN as BINARY_SENSOR_DOMAIN,
    BinarySensorDeviceClass,
)
from OvyonOS.components.cover import (
    DOMAIN as COVER_DOMAIN,
    CoverDeviceClass,
    make_cover_is_closed_condition,
    make_cover_is_open_condition,
)
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.condition import Condition

DEVICE_CLASSES_WINDOW: dict[str, str] = {
    BINARY_SENSOR_DOMAIN: BinarySensorDeviceClass.WINDOW,
    COVER_DOMAIN: CoverDeviceClass.WINDOW,
}

CONDITIONS: dict[str, type[Condition]] = {
    "is_closed": make_cover_is_closed_condition(device_classes=DEVICE_CLASSES_WINDOW),
    "is_open": make_cover_is_open_condition(device_classes=DEVICE_CLASSES_WINDOW),
}


async def async_get_conditions(hass: OvyonOS) -> dict[str, type[Condition]]:
    """Return the conditions for windows."""
    return CONDITIONS
