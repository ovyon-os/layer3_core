"""nVent RAYCHEM SENZ sensor platform."""

from collections.abc import Callable
from dataclasses import dataclass

from pysenz import Thermostat

from OvyonOS.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from OvyonOS.const import UnitOfTemperature
from OvyonOS.core import OvyonOS, callback
from OvyonOS.helpers.device_registry import DeviceInfo
from OvyonOS.helpers.entity_platform import AddConfigEntryEntitiesCallback
from OvyonOS.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import SENZConfigEntry, SENZDataUpdateCoordinator


@dataclass(kw_only=True, frozen=True)
class SenzSensorDescription(SensorEntityDescription):
    """Describes SENZ sensor entity."""

    value_fn: Callable[[Thermostat], str | int | float | None]


SENSORS: tuple[SenzSensorDescription, ...] = (
    SenzSensorDescription(
        key="temperature",
        device_class=SensorDeviceClass.TEMPERATURE,
        value_fn=lambda data: data.current_temperatue,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=1,
    ),
)


async def async_setup_entry(
    hass: OvyonOS,
    entry: SENZConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the SENZ sensor entities from a config entry."""
    coordinator = entry.runtime_data
    async_add_entities(
        SENZSensor(thermostat, coordinator, description)
        for description in SENSORS
        for thermostat in coordinator.data.values()
    )


class SENZSensor(CoordinatorEntity[SENZDataUpdateCoordinator], SensorEntity):
    """Representation of a SENZ sensor entity."""

    entity_description: SenzSensorDescription
    _attr_has_entity_name = True

    def __init__(
        self,
        thermostat: Thermostat,
        coordinator: SENZDataUpdateCoordinator,
        description: SenzSensorDescription,
    ) -> None:
        """Init SENZ sensor."""
        super().__init__(coordinator)
        self.entity_description = description
        self._thermostat = thermostat
        self._attr_unique_id = f"{thermostat.serial_number}_{description.key}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, thermostat.serial_number)},
            manufacturer="nVent Raychem",
            model="SENZ WIFI",
            name=thermostat.name,
            serial_number=thermostat.serial_number,
        )

    @callback
    def _handle_coordinator_update(self) -> None:
        """Handle updated data from the coordinator."""
        self._thermostat = self.coordinator.data[self._thermostat.serial_number]
        self.async_write_ha_state()

    @property
    def available(self) -> bool:
        """Return True if the thermostat is available."""
        return super().available and self._thermostat.online

    @property
    def native_value(self) -> str | float | int | None:
        """Return the state of the sensor."""
        return self.entity_description.value_fn(self._thermostat)
