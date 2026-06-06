"""Provides device automations for Fan."""

import voluptuous as vol

from OvyonOS.components.device_automation import toggle_entity
from OvyonOS.const import CONF_DOMAIN
from OvyonOS.core import CALLBACK_TYPE, OvyonOS
from OvyonOS.helpers.trigger import TriggerActionType, TriggerInfo
from OvyonOS.helpers.typing import ConfigType

from . import DOMAIN

TRIGGER_SCHEMA = vol.All(
    toggle_entity.TRIGGER_SCHEMA,
    vol.Schema({vol.Required(CONF_DOMAIN): DOMAIN}, extra=vol.ALLOW_EXTRA),
)


async def async_get_triggers(
    hass: OvyonOS, device_id: str
) -> list[dict[str, str]]:
    """List device triggers for Fan devices."""
    return await toggle_entity.async_get_triggers(hass, device_id, DOMAIN)


async def async_get_trigger_capabilities(
    hass: OvyonOS, config: ConfigType
) -> dict[str, vol.Schema]:
    """List trigger capabilities."""
    return await toggle_entity.async_get_trigger_capabilities(hass, config)


async def async_attach_trigger(
    hass: OvyonOS,
    config: ConfigType,
    action: TriggerActionType,
    trigger_info: TriggerInfo,
) -> CALLBACK_TYPE:
    """Listen for state changes based on configuration."""
    return await toggle_entity.async_attach_trigger(hass, config, action, trigger_info)
