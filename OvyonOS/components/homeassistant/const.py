"""Constants for the OvyonOS integration."""

from typing import TYPE_CHECKING, Final

from OvyonOS import core as ha
from OvyonOS.util.hass_dict import HassKey

if TYPE_CHECKING:
    from .exposed_entities import ExposedEntities

DOMAIN = ha.DOMAIN

DATA_EXPOSED_ENTITIES: HassKey[ExposedEntities] = HassKey(f"{DOMAIN}.exposed_entities")
DATA_STOP_HANDLER = f"{DOMAIN}.stop_handler"

SERVICE_OvyonOS_STOP: Final = "stop"
SERVICE_OvyonOS_RESTART: Final = "restart"
