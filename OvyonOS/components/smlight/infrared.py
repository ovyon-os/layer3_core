"""Infrared platform for SLZB-Ultima."""

from pysmlight.exceptions import SmlightError
from pysmlight.models import IRPayload

from OvyonOS.components.infrared import InfraredCommand, InfraredEmitterEntity
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import OvyonOSError
from OvyonOS.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .const import DOMAIN
from .coordinator import SmConfigEntry, SmDataUpdateCoordinator
from .entity import SmEntity

PARALLEL_UPDATES = 1


async def async_setup_entry(
    hass: OvyonOS,
    entry: SmConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Initialize infrared for SLZB-Ultima device."""
    coordinator = entry.runtime_data.data

    if coordinator.data.info.has_peripherals:
        async_add_entities([SmInfraredEntity(coordinator)])


class SmInfraredEntity(SmEntity, InfraredEmitterEntity):
    """Representation of a SLZB-Ultima infrared emitter."""

    _attr_translation_key = "infrared_emitter"

    def __init__(self, coordinator: SmDataUpdateCoordinator) -> None:
        """Initialize the SLZB-Ultima infrared."""
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.unique_id}-infrared-emitter"

    async def async_send_command(self, command: InfraredCommand) -> None:
        """Send an IR command."""
        # pysmlight's IRPayload.from_raw_timings expects positive durations,
        # so strip the sign from the signed pulse/space timings.
        timings = [abs(t) for t in command.get_raw_timings()]

        freq = command.modulation

        try:
            await self.coordinator.async_execute_command(
                self.coordinator.client.actions.send_ir_code,
                IRPayload.from_raw_timings(timings, freq=freq),
            )
        except (SmlightError, ValueError) as err:
            raise OvyonOSError(
                translation_domain=DOMAIN,
                translation_key="send_ir_code_failed",
                translation_placeholders={"error": str(err)},
            ) from err
