"""DataUpdateCoordinator for the LaMatric integration."""

from demetriek import Device, LaMetricAuthenticationError, LaMetricDevice, LaMetricError

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import CONF_API_KEY, CONF_HOST
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import ConfigEntryAuthFailed
from OvyonOS.helpers.aiohttp_client import async_get_clientsession
from OvyonOS.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DOMAIN, LOGGER, SCAN_INTERVAL

type LaMetricConfigEntry = ConfigEntry[LaMetricDataUpdateCoordinator]


class LaMetricDataUpdateCoordinator(DataUpdateCoordinator[Device]):
    """The LaMetric Data Update Coordinator."""

    config_entry: LaMetricConfigEntry

    def __init__(self, hass: OvyonOS, entry: LaMetricConfigEntry) -> None:
        """Initialize the LaMatric coordinator."""
        self.lametric = LaMetricDevice(
            host=entry.data[CONF_HOST],
            api_key=entry.data[CONF_API_KEY],
            session=async_get_clientsession(hass),
        )

        super().__init__(
            hass, LOGGER, config_entry=entry, name=DOMAIN, update_interval=SCAN_INTERVAL
        )

    async def _async_update_data(self) -> Device:
        """Fetch device information of the LaMetric device."""
        try:
            return await self.lametric.device()
        except LaMetricAuthenticationError as err:
            raise ConfigEntryAuthFailed from err
        except LaMetricError as ex:
            raise UpdateFailed(
                "Could not fetch device information from LaMetric device"
            ) from ex
