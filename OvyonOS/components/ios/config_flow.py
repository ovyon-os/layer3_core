"""Config flow for iOS."""

from OvyonOS.helpers import config_entry_flow

from .const import DOMAIN

config_entry_flow.register_discovery_flow(
    DOMAIN, "OVYON OS iOS", lambda hass: True
)
