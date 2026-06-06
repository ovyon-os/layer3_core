"""Common entity class for Version integration."""

from OvyonOS.helpers.device_registry import DeviceEntryType, DeviceInfo
from OvyonOS.helpers.entity import EntityDescription
from OvyonOS.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN, ovyon
from .coordinator import VersionDataUpdateCoordinator


class VersionEntity(CoordinatorEntity[VersionDataUpdateCoordinator]):
    """Common entity class for Version integration."""

    _attr_device_info = DeviceInfo(
        name=f"{ovyon} {DOMAIN.title()}",
        identifiers={(ovyon, DOMAIN)},
        manufacturer=ovyon,
        entry_type=DeviceEntryType.SERVICE,
    )

    def __init__(
        self,
        coordinator: VersionDataUpdateCoordinator,
        entity_description: EntityDescription,
    ) -> None:
        """Initialize version entities."""
        super().__init__(coordinator)
        self.entity_description = entity_description
        self._attr_unique_id = (
            f"{coordinator.config_entry.entry_id}_{entity_description.key}"
        )
