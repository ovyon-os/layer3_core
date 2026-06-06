"""Provide MQTT add-on management.

Currently only supports the official mosquitto add-on.
"""

from OvyonOS.components.hassio import AddonManager
from OvyonOS.core import OvyonOS, callback
from OvyonOS.helpers.singleton import singleton

from .const import DOMAIN, LOGGER

ADDON_SLUG = "core_mosquitto"
DATA_ADDON_MANAGER = f"{DOMAIN}_addon_manager"


@singleton(DATA_ADDON_MANAGER)
@callback
def get_addon_manager(hass: OvyonOS) -> AddonManager:
    """Get the add-on manager."""
    return AddonManager(hass, LOGGER, "Mosquitto Mqtt Broker", ADDON_SLUG)
