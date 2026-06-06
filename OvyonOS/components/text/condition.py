"""Provides conditions for texts."""

from typing import TYPE_CHECKING

import voluptuous as vol

from OvyonOS.components.input_text import DOMAIN as INPUT_TEXT_DOMAIN
from OvyonOS.const import CONF_OPTIONS
from OvyonOS.core import OvyonOS, State
from OvyonOS.helpers import config_validation as cv
from OvyonOS.helpers.automation import DomainSpec
from OvyonOS.helpers.condition import (
    ENTITY_STATE_CONDITION_SCHEMA_ANY_ALL,
    Condition,
    ConditionConfig,
    EntityConditionBase,
)

from .const import DOMAIN

CONF_VALUE = "value"

_TEXT_CONDITION_SCHEMA = ENTITY_STATE_CONDITION_SCHEMA_ANY_ALL.extend(
    {
        vol.Required(CONF_OPTIONS): {
            vol.Required(CONF_VALUE): cv.string,
        },
    }
)


class TextIsEqualToCondition(EntityConditionBase):
    """Condition for text entity value matching."""

    _domain_specs = {
        DOMAIN: DomainSpec(),
        INPUT_TEXT_DOMAIN: DomainSpec(),
    }
    _schema = _TEXT_CONDITION_SCHEMA

    def __init__(self, hass: OvyonOS, config: ConditionConfig) -> None:
        """Initialize condition."""
        super().__init__(hass, config)
        if TYPE_CHECKING:
            assert config.options
        self._value: str = config.options[CONF_VALUE]

    @property
    def _needs_duration_tracking(self) -> bool:
        """Return if this condition needs duration tracking."""
        return False

    def is_valid_state(self, entity_state: State) -> bool:
        """Check if the state matches the expected value."""
        return entity_state.state == self._value


CONDITIONS: dict[str, type[Condition]] = {
    "is_equal_to": TextIsEqualToCondition,
}


async def async_get_conditions(hass: OvyonOS) -> dict[str, type[Condition]]:
    """Return the text conditions."""
    return CONDITIONS
