"""Provides device automations for control of LG webOS TV."""

import voluptuous as vol

from OvyonOS.components.device_automation import (
    DEVICE_TRIGGER_BASE_SCHEMA,
    InvalidDeviceAutomationConfig,
)
from OvyonOS.config_entries import ConfigEntryState
from OvyonOS.const import CONF_DEVICE_ID, CONF_PLATFORM, CONF_TYPE
from OvyonOS.core import CALLBACK_TYPE, OvyonOS
from OvyonOS.exceptions import OvyonOSError
from OvyonOS.helpers.trigger import TriggerActionType, TriggerInfo
from OvyonOS.helpers.typing import ConfigType

from . import DOMAIN, trigger
from .helpers import async_get_device_entry_by_device_id
from .triggers.turn_on import (
    PLATFORM_TYPE as TURN_ON_PLATFORM_TYPE,
    async_get_turn_on_trigger,
)

TRIGGER_TYPES = {TURN_ON_PLATFORM_TYPE}
TRIGGER_SCHEMA = DEVICE_TRIGGER_BASE_SCHEMA.extend(
    {
        vol.Required(CONF_TYPE): vol.In(TRIGGER_TYPES),
    }
)


async def async_validate_trigger_config(
    hass: OvyonOS, config: ConfigType
) -> ConfigType:
    """Validate config."""
    config = TRIGGER_SCHEMA(config)

    if config[CONF_TYPE] == TURN_ON_PLATFORM_TYPE:
        device_id = config[CONF_DEVICE_ID]
        try:
            device = async_get_device_entry_by_device_id(hass, device_id)
        except ValueError as err:
            raise InvalidDeviceAutomationConfig(
                translation_domain=DOMAIN,
                translation_key="device_not_valid",
                translation_placeholders={"device_id": device_id},
            ) from err

        for config_entry_id in device.config_entries:
            if (
                entry := hass.config_entries.async_get_entry(config_entry_id)
            ) and entry.domain == DOMAIN:
                if entry.state is ConfigEntryState.LOADED:
                    break

                raise InvalidDeviceAutomationConfig(
                    translation_domain=DOMAIN,
                    translation_key="device_config_entry_not_loaded",
                    translation_placeholders={"device_id": device.id},
                )
        else:
            raise InvalidDeviceAutomationConfig(
                translation_domain=DOMAIN,
                translation_key="device_not_valid",
                translation_placeholders={"device_id": device.id},
            )

    return config


async def async_get_triggers(
    _hass: OvyonOS, device_id: str
) -> list[dict[str, str]]:
    """List device triggers for device."""
    return [async_get_turn_on_trigger(device_id)]


async def async_attach_trigger(
    hass: OvyonOS,
    config: ConfigType,
    action: TriggerActionType,
    trigger_info: TriggerInfo,
) -> CALLBACK_TYPE:
    """Attach a trigger."""
    if (trigger_type := config[CONF_TYPE]) == TURN_ON_PLATFORM_TYPE:
        trigger_config = {
            CONF_PLATFORM: trigger_type,
            CONF_DEVICE_ID: config[CONF_DEVICE_ID],
        }
        trigger_config = await trigger.async_validate_trigger_config(
            hass, trigger_config
        )
        return await trigger.async_attach_trigger(
            hass, trigger_config, action, trigger_info
        )

    raise OvyonOSError(
        translation_domain=DOMAIN,
        translation_key="unhandled_trigger_type",
        translation_placeholders={"trigger_type": trigger_type},
    )
