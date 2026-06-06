"""Provides conditions for counters."""

from OvyonOS.core import OvyonOS
from OvyonOS.helpers.condition import Condition, make_entity_numerical_condition

DOMAIN = "counter"

CONDITIONS: dict[str, type[Condition]] = {
    "is_value": make_entity_numerical_condition(DOMAIN),
}


async def async_get_conditions(hass: OvyonOS) -> dict[str, type[Condition]]:
    """Return the conditions for counters."""
    return CONDITIONS
