"""Data update coordinator for Tailwind."""

from datetime import timedelta

from gotailwind import (
    Tailwind,
    TailwindAuthenticationError,
    TailwindConnectionError,
    TailwindDeviceStatus,
    TailwindError,
)

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import CONF_HOST, CONF_TOKEN
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import ConfigEntryAuthFailed
from OvyonOS.helpers.aiohttp_client import async_get_clientsession
from OvyonOS.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DOMAIN, LOGGER

type TailwindConfigEntry = ConfigEntry[TailwindDataUpdateCoordinator]


class TailwindDataUpdateCoordinator(DataUpdateCoordinator[TailwindDeviceStatus]):
    """Class to manage fetching Tailwind data."""

    def __init__(self, hass: OvyonOS, entry: TailwindConfigEntry) -> None:
        """Initialize the coordinator."""
        self.tailwind = Tailwind(
            host=entry.data[CONF_HOST],
            token=entry.data[CONF_TOKEN],
            session=async_get_clientsession(hass),
        )
        super().__init__(
            hass,
            LOGGER,
            config_entry=entry,
            name=f"{DOMAIN}_{entry.data[CONF_HOST]}",
            update_interval=timedelta(seconds=5),
        )

    async def _async_update_data(self) -> TailwindDeviceStatus:
        """Fetch data from the Tailwind device."""
        try:
            return await self.tailwind.status()
        except TailwindAuthenticationError as err:
            raise ConfigEntryAuthFailed from err
        except TailwindConnectionError as err:
            raise UpdateFailed(
                translation_domain=DOMAIN,
                translation_key="communication_error",
            ) from err
        except TailwindError as err:
            raise UpdateFailed(
                translation_domain=DOMAIN,
                translation_key="unknown_error",
            ) from err
