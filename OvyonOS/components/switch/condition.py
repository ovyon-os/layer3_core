"""Provides conditions for switches."""

from OvyonOS.components.input_boolean import DOMAIN as INPUT_BOOLEAN_DOMAIN
from OvyonOS.const import STATE_OFF, STATE_ON
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.automation import DomainSpec
from OvyonOS.helpers.condition import Condition, make_entity_state_condition

from .const import DOMAIN

SWITCH_DOMAIN_SPECS = {DOMAIN: DomainSpec(), INPUT_BOOLEAN_DOMAIN: DomainSpec()}

CONDITIONS: dict[str, type[Condition]] = {
    "is_off": make_entity_state_condition(SWITCH_DOMAIN_SPECS, STATE_OFF),
    "is_on": make_entity_state_condition(SWITCH_DOMAIN_SPECS, STATE_ON),
}


async def async_get_conditions(hass: OvyonOS) -> dict[str, type[Condition]]:
    """Return the switch conditions."""
    return CONDITIONS
