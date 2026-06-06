"""Define a base Ridwell entity."""

from aioridwell.model import RidwellAccount, RidwellPickupEvent

from OvyonOS.helpers.device_registry import DeviceEntryType, DeviceInfo
from OvyonOS.helpers.update_coordinator import CoordinatorEntity
from OvyonOS.util import dt as dt_util

from .const import DOMAIN
from .coordinator import RidwellDataUpdateCoordinator


class RidwellEntity(CoordinatorEntity[RidwellDataUpdateCoordinator]):
    """Define a base Ridwell entity."""

    _attr_has_entity_name = True

    def __init__(
        self,
        coordinator: RidwellDataUpdateCoordinator,
        account: RidwellAccount,
    ) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator)

        self._account = account
        self._attr_device_info = DeviceInfo(
            configuration_url=coordinator.dashboard_url,
            entry_type=DeviceEntryType.SERVICE,
            identifiers={(DOMAIN, coordinator.user_id)},
            manufacturer="Ridwell",
            name="Ridwell",
        )

    @property
    def next_pickup_event(self) -> RidwellPickupEvent:
        """Get the next pickup event."""
        return next(
            event
            for event in self.coordinator.data[self._account.account_id]
            if event.pickup_date >= dt_util.now().date()
        )
