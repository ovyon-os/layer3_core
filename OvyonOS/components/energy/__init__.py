"""The Energy integration."""

from OvyonOS.components import frontend
from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import config_validation as cv, discovery
from OvyonOS.helpers.typing import ConfigType

from . import websocket_api
from .const import DOMAIN
from .data import async_get_manager

CONFIG_SCHEMA = cv.empty_config_schema(DOMAIN)


async def is_configured(hass: OvyonOS) -> bool:
    """Return a boolean to indicate if energy is configured."""
    manager = await async_get_manager(hass)
    if manager.data is None:
        return False
    return bool(manager.data != manager.default_preferences())


async def async_setup(hass: OvyonOS, config: ConfigType) -> bool:
    """Set up Energy."""
    websocket_api.async_setup(hass)
    frontend.async_register_built_in_panel(hass, DOMAIN, DOMAIN, "mdi:lightning-bolt")

    hass.async_create_task(
        discovery.async_load_platform(hass, Platform.SENSOR, DOMAIN, {}, config),
        eager_start=True,
    )
    hass.data[DOMAIN] = {
        "cost_sensors": {},
    }

    return True
