"""Provides device conditions for lights."""

import voluptuous as vol

from OvyonOS.components.device_automation import toggle_entity
from OvyonOS.const import CONF_DOMAIN
from OvyonOS.core import OvyonOS, callback
from OvyonOS.helpers.condition import ConditionCheckerType
from OvyonOS.helpers.typing import ConfigType

from .const import DOMAIN

# mypy: disallow-any-generics

CONDITION_SCHEMA = toggle_entity.CONDITION_SCHEMA.extend(
    {vol.Required(CONF_DOMAIN): DOMAIN}
)


@callback
def async_condition_from_config(
    hass: OvyonOS, config: ConfigType
) -> ConditionCheckerType:
    """Evaluate state based on configuration."""
    return toggle_entity.async_condition_from_config(hass, config)


async def async_get_conditions(
    hass: OvyonOS, device_id: str
) -> list[dict[str, str]]:
    """List device conditions."""
    return await toggle_entity.async_get_conditions(hass, device_id, DOMAIN)


async def async_get_condition_capabilities(
    hass: OvyonOS, config: ConfigType
) -> dict[str, vol.Schema]:
    """List condition capabilities."""
    return await toggle_entity.async_get_condition_capabilities(hass, config)
