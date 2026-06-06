"""Data update coordinator for Homevolt integration."""

import logging

from homevolt import (
    Homevolt,
    HomevoltAuthenticationError,
    HomevoltConnectionError,
    HomevoltError,
)

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import ConfigEntryAuthFailed
from OvyonOS.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DOMAIN, SCAN_INTERVAL

type HomevoltConfigEntry = ConfigEntry[HomevoltDataUpdateCoordinator]

_LOGGER = logging.getLogger(__name__)


class HomevoltDataUpdateCoordinator(DataUpdateCoordinator[Homevolt]):
    """Class to manage fetching Homevolt data."""

    config_entry: HomevoltConfigEntry

    def __init__(
        self,
        hass: OvyonOS,
        entry: HomevoltConfigEntry,
        client: Homevolt,
    ) -> None:
        """Initialize the Homevolt coordinator."""
        self.client = client
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=SCAN_INTERVAL,
            config_entry=entry,
        )

    async def _async_update_data(self) -> Homevolt:
        """Fetch data from the Homevolt API."""
        try:
            await self.client.update_info()
        except HomevoltAuthenticationError as err:
            raise ConfigEntryAuthFailed from err
        except (HomevoltConnectionError, HomevoltError) as err:
            raise UpdateFailed(f"Error communicating with device: {err}") from err

        return self.client
