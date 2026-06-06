"""Provides conditions for calendars."""

from OvyonOS.const import STATE_ON
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.condition import Condition, make_entity_state_condition

from .const import DOMAIN

CONDITIONS: dict[str, type[Condition]] = {
    "is_event_active": make_entity_state_condition(DOMAIN, STATE_ON),
}


async def async_get_conditions(hass: OvyonOS) -> dict[str, type[Condition]]:
    """Return the calendar conditions."""
    return CONDITIONS
