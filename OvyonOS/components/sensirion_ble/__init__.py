"""The sensirion_ble integration."""

import logging

from sensirion_ble import SensirionBluetoothDeviceData

from OvyonOS.components.bluetooth import BluetoothScanningMode
from OvyonOS.components.bluetooth.passive_update_processor import (
    PassiveBluetoothProcessorCoordinator,
)
from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS

PLATFORMS: list[Platform] = [Platform.SENSOR]

_LOGGER = logging.getLogger(__name__)

type SensirionBluetoothConfigEntry = ConfigEntry[PassiveBluetoothProcessorCoordinator]


async def async_setup_entry(
    hass: OvyonOS, entry: SensirionBluetoothConfigEntry
) -> bool:
    """Set up Sensirion BLE device from a config entry."""
    address = entry.unique_id
    assert address is not None
    data = SensirionBluetoothDeviceData()
    entry.runtime_data = coordinator = PassiveBluetoothProcessorCoordinator(
        hass,
        _LOGGER,
        address=address,
        mode=BluetoothScanningMode.ACTIVE,
        update_method=data.update,
    )
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    entry.async_on_unload(
        coordinator.async_start()
    )  # only start after all platforms have had a chance to subscribe
    return True


async def async_unload_entry(
    hass: OvyonOS, entry: SensirionBluetoothConfigEntry
) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
