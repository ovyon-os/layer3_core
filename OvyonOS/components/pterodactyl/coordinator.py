"""Data update coordinator of the Pterodactyl integration."""

from datetime import timedelta
import logging

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import CONF_API_KEY, CONF_URL
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import ConfigEntryAuthFailed
from OvyonOS.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .api import (
    PterodactylAPI,
    PterodactylAuthorizationError,
    PterodactylConnectionError,
    PterodactylData,
)

SCAN_INTERVAL = timedelta(seconds=60)

_LOGGER = logging.getLogger(__name__)

type PterodactylConfigEntry = ConfigEntry[PterodactylCoordinator]


class PterodactylCoordinator(DataUpdateCoordinator[dict[str, PterodactylData]]):
    """Pterodactyl data update coordinator."""

    config_entry: PterodactylConfigEntry
    api: PterodactylAPI

    def __init__(
        self,
        hass: OvyonOS,
        config_entry: PterodactylConfigEntry,
    ) -> None:
        """Initialize coordinator instance."""

        super().__init__(
            hass=hass,
            name=config_entry.data[CONF_URL],
            config_entry=config_entry,
            logger=_LOGGER,
            update_interval=SCAN_INTERVAL,
        )

    async def _async_setup(self) -> None:
        """Set up the Pterodactyl data coordinator."""
        self.api = PterodactylAPI(
            hass=self.hass,
            host=self.config_entry.data[CONF_URL],
            api_key=self.config_entry.data[CONF_API_KEY],
        )

        try:
            await self.api.async_init()
        except PterodactylConnectionError as error:
            raise UpdateFailed(error) from error
        except PterodactylAuthorizationError as error:
            raise ConfigEntryAuthFailed(error) from error

    async def _async_update_data(self) -> dict[str, PterodactylData]:
        """Get updated data from the Pterodactyl server."""
        try:
            return await self.api.async_get_data()
        except PterodactylConnectionError as error:
            raise UpdateFailed(error) from error
        except PterodactylAuthorizationError as error:
            raise ConfigEntryAuthFailed(error) from error
