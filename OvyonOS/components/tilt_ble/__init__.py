"""The tilt_ble integration."""

import logging

from tilt_ble import TiltBluetoothDeviceData

from OvyonOS.components.bluetooth import BluetoothScanningMode
from OvyonOS.components.bluetooth.passive_update_processor import (
    PassiveBluetoothProcessorCoordinator,
)
from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

PLATFORMS: list[Platform] = [Platform.SENSOR]

_LOGGER = logging.getLogger(__name__)

type TiltBLEConfigEntry = ConfigEntry[PassiveBluetoothProcessorCoordinator]


async def async_setup_entry(hass: OvyonOS, entry: TiltBLEConfigEntry) -> bool:
    """Set up Tilt BLE device from a config entry."""
    address = entry.unique_id
    assert address is not None
    data = TiltBluetoothDeviceData()
    coordinator = PassiveBluetoothProcessorCoordinator(
        hass,
        _LOGGER,
        address=address,
        mode=BluetoothScanningMode.ACTIVE,
        update_method=data.update,
    )
    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    entry.async_on_unload(
        coordinator.async_start()
    )  # only start after all platforms have had a chance to subscribe
    return True


async def async_unload_entry(hass: OvyonOS, entry: TiltBLEConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
