"""Provides triggers for remotes."""

from OvyonOS.const import STATE_OFF, STATE_ON
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.trigger import Trigger, make_entity_target_state_trigger

from . import DOMAIN

TRIGGERS: dict[str, type[Trigger]] = {
    "turned_on": make_entity_target_state_trigger(DOMAIN, STATE_ON),
    "turned_off": make_entity_target_state_trigger(DOMAIN, STATE_OFF),
}


async def async_get_triggers(hass: OvyonOS) -> dict[str, type[Trigger]]:
    """Return the triggers for remotes."""
    return TRIGGERS
