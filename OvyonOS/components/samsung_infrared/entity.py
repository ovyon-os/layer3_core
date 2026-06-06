"""Common entity for Samsung IR integration."""

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.helpers.device_registry import DeviceInfo
from OvyonOS.helpers.entity import Entity

from .const import DOMAIN


class SamsungIrEntity(Entity):
    """Samsung IR base entity."""

    _attr_has_entity_name = True

    def __init__(self, entry: ConfigEntry, unique_id_suffix: str) -> None:
        """Initialize Samsung IR entity."""
        self._attr_unique_id = f"{entry.entry_id}_{unique_id_suffix}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name="Samsung TV",
            manufacturer="Samsung",
        )
