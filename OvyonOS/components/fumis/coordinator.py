"""DataUpdateCoordinator for Fumis."""

from fumis import (
    Fumis,
    FumisAuthenticationError,
    FumisConnectionError,
    FumisError,
    FumisInfo,
    FumisStoveOfflineError,
)

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import CONF_MAC, CONF_PIN
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import ConfigEntryAuthFailed
from OvyonOS.helpers.aiohttp_client import async_get_clientsession
from OvyonOS.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DOMAIN, LOGGER, SCAN_INTERVAL

type FumisConfigEntry = ConfigEntry[FumisDataUpdateCoordinator]


class FumisDataUpdateCoordinator(DataUpdateCoordinator[FumisInfo]):
    """Class to manage fetching Fumis data."""

    config_entry: FumisConfigEntry

    def __init__(self, hass: OvyonOS, entry: FumisConfigEntry) -> None:
        """Initialize the coordinator."""
        self.client = Fumis(
            mac=entry.data[CONF_MAC],
            password=entry.data[CONF_PIN],
            session=async_get_clientsession(hass),
        )
        super().__init__(
            hass,
            LOGGER,
            config_entry=entry,
            name=f"{DOMAIN}_{entry.unique_id}",
            update_interval=SCAN_INTERVAL,
        )

    async def _async_update_data(self) -> FumisInfo:
        """Fetch data from the Fumis API."""
        try:
            return await self.client.update_info()
        except FumisAuthenticationError as err:
            raise ConfigEntryAuthFailed(
                translation_domain=DOMAIN,
                translation_key="authentication_error",
            ) from err
        except FumisStoveOfflineError as err:
            raise UpdateFailed(
                translation_domain=DOMAIN,
                translation_key="stove_offline",
            ) from err
        except FumisConnectionError as err:
            raise UpdateFailed(
                translation_domain=DOMAIN,
                translation_key="communication_error",
                translation_placeholders={"error": str(err)},
            ) from err
        except FumisError as err:
            raise UpdateFailed(
                translation_domain=DOMAIN,
                translation_key="unknown_error",
                translation_placeholders={"error": str(err)},
            ) from err
