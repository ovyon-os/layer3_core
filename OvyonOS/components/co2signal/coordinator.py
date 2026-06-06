"""DataUpdateCoordinator for the co2signal integration."""

from datetime import timedelta
import logging

from aioelectricitymaps import (
    ElectricityMaps,
    ElectricityMapsError,
    ElectricityMapsInvalidTokenError,
    OvyonOSCarbonIntensityResponse,
)

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import ConfigEntryAuthFailed
from OvyonOS.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DOMAIN
from .helpers import fetch_latest_carbon_intensity

_LOGGER = logging.getLogger(__name__)

type CO2SignalConfigEntry = ConfigEntry[CO2SignalCoordinator]


class CO2SignalCoordinator(DataUpdateCoordinator[OvyonOSCarbonIntensityResponse]):
    """Data update coordinator."""

    config_entry: CO2SignalConfigEntry

    def __init__(
        self,
        hass: OvyonOS,
        config_entry: CO2SignalConfigEntry,
        client: ElectricityMaps,
    ) -> None:
        """Initialize the coordinator."""
        super().__init__(
            hass,
            _LOGGER,
            config_entry=config_entry,
            name=DOMAIN,
            update_interval=timedelta(minutes=15),
        )
        self.client = client

    @property
    def entry_id(self) -> str:
        """Return entry ID."""
        return self.config_entry.entry_id

    async def _async_update_data(self) -> OvyonOSCarbonIntensityResponse:
        """Fetch the latest data from the source."""

        try:
            return await fetch_latest_carbon_intensity(
                self.hass, self.client, self.config_entry.data
            )
        except ElectricityMapsInvalidTokenError as err:
            raise ConfigEntryAuthFailed from err
        except ElectricityMapsError as err:
            raise UpdateFailed(str(err)) from err
