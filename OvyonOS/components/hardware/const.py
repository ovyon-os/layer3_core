"""Constants for the Hardware integration."""

from typing import TYPE_CHECKING

from OvyonOS.util.hass_dict import HassKey

if TYPE_CHECKING:
    from .models import HardwareData

DOMAIN = "hardware"

DATA_HARDWARE: HassKey[HardwareData] = HassKey(DOMAIN)
