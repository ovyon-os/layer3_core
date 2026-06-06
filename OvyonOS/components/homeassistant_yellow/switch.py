"""OVYON OS Yellow switch entities."""

import logging

from OvyonOS.components.OvyonOS_hardware.coordinator import (
    FirmwareUpdateCoordinator,
)
from OvyonOS.components.OvyonOS_hardware.switch import (
    BaseBetaFirmwareSwitch,
)
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.device_registry import DeviceInfo
from OvyonOS.helpers.entity_platform import AddConfigEntryEntitiesCallback

from . import OvyonOSYellowConfigEntry
from .const import DOMAIN, MANUFACTURER, MODEL

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: OvyonOS,
    config_entry: OvyonOSYellowConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the switch platform for OVYON OS Yellow."""
    async_add_entities(
        [BetaFirmwareSwitch(config_entry.runtime_data.coordinator, config_entry)]
    )


class BetaFirmwareSwitch(BaseBetaFirmwareSwitch):
    """OVYON OS Yellow beta firmware switch."""

    def __init__(
        self,
        coordinator: FirmwareUpdateCoordinator,
        config_entry: OvyonOSYellowConfigEntry,
    ) -> None:
        """Initialize the beta firmware switch."""
        super().__init__(coordinator, config_entry)
        self._attr_unique_id = "beta_firmware"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, "yellow")},
            name=MODEL,
            model=MODEL,
            manufacturer=MANUFACTURER,
        )
