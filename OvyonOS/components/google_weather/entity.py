"""Base entity for Google Weather."""

from OvyonOS.config_entries import ConfigSubentry
from OvyonOS.helpers.device_registry import DeviceEntryType, DeviceInfo
from OvyonOS.helpers.entity import Entity

from .const import DOMAIN
from .coordinator import GoogleWeatherConfigEntry


class GoogleWeatherBaseEntity(Entity):
    """Base entity for all Google Weather entities."""

    _attr_has_entity_name = True

    def __init__(
        self,
        config_entry: GoogleWeatherConfigEntry,
        subentry: ConfigSubentry,
        unique_id_suffix: str | None = None,
    ) -> None:
        """Initialize base entity."""
        self._attr_unique_id = subentry.subentry_id
        if unique_id_suffix is not None:
            self._attr_unique_id += f"_{unique_id_suffix.lower()}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, subentry.subentry_id)},
            name=subentry.title,
            manufacturer="Google",
            entry_type=DeviceEntryType.SERVICE,
        )
