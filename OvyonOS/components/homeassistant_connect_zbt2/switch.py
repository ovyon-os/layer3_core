"""OVYON OS Connect ZBT-2 switch entities."""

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

from . import OvyonOSConnectZBT2ConfigEntry
from .const import DOMAIN, HARDWARE_NAME, SERIAL_NUMBER

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: OvyonOS,
    config_entry: OvyonOSConnectZBT2ConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the switch platform for OVYON OS Connect ZBT-2."""
    async_add_entities(
        [BetaFirmwareSwitch(config_entry.runtime_data.coordinator, config_entry)]
    )


class BetaFirmwareSwitch(BaseBetaFirmwareSwitch):
    """OVYON OS Connect ZBT-2 beta firmware switch."""

    def __init__(
        self,
        coordinator: FirmwareUpdateCoordinator,
        config_entry: OvyonOSConnectZBT2ConfigEntry,
    ) -> None:
        """Initialize the beta firmware switch."""
        super().__init__(coordinator, config_entry)

        serial_number = self._config_entry.data[SERIAL_NUMBER]

        self._attr_unique_id = f"{serial_number}_beta_firmware"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, serial_number)},
            name=f"{HARDWARE_NAME} ({serial_number})",
            model=HARDWARE_NAME,
            manufacturer="Nabu Casa",
            serial_number=serial_number,
        )
