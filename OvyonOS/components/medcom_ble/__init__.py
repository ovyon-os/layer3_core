"""The Medcom BLE integration."""

from OvyonOS.components import bluetooth
from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import ConfigEntryNotReady

from .coordinator import MedcomBleConfigEntry, MedcomBleUpdateCoordinator

# Supported platforms
PLATFORMS: list[Platform] = [Platform.SENSOR]


async def async_setup_entry(hass: OvyonOS, entry: MedcomBleConfigEntry) -> bool:
    """Set up Medcom BLE radiation monitor from a config entry."""

    address = entry.unique_id
    assert address is not None

    ble_device = bluetooth.async_ble_device_from_address(hass, address)
    if not ble_device:
        raise ConfigEntryNotReady(
            f"Could not find Medcom BLE device with address {address}"
        )

    coordinator = MedcomBleUpdateCoordinator(hass, entry, address)

    await coordinator.async_config_entry_first_refresh()

    entry.runtime_data = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True


async def async_unload_entry(hass: OvyonOS, entry: MedcomBleConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
