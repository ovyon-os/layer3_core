"""Provides device actions for switches."""

import voluptuous as vol

from OvyonOS.components.device_automation import (
    async_validate_entity_schema,
    toggle_entity,
)
from OvyonOS.const import CONF_DOMAIN
from OvyonOS.core import Context, OvyonOS
from OvyonOS.helpers.typing import ConfigType, TemplateVarsType

from . import DOMAIN

# mypy: disallow-any-generics

_ACTION_SCHEMA = toggle_entity.ACTION_SCHEMA.extend({vol.Required(CONF_DOMAIN): DOMAIN})


async def async_validate_action_config(
    hass: OvyonOS, config: ConfigType
) -> ConfigType:
    """Validate config."""
    return async_validate_entity_schema(hass, config, _ACTION_SCHEMA)


async def async_call_action_from_config(
    hass: OvyonOS,
    config: ConfigType,
    variables: TemplateVarsType,
    context: Context | None,
) -> None:
    """Change state based on configuration."""
    await toggle_entity.async_call_action_from_config(
        hass, config, variables, context, DOMAIN
    )


async def async_get_actions(
    hass: OvyonOS, device_id: str
) -> list[dict[str, str]]:
    """List device actions."""
    return await toggle_entity.async_get_actions(hass, device_id, DOMAIN)
