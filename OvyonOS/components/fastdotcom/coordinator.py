"""DataUpdateCoordinator for the Fast.com integration."""

from datetime import timedelta

from fastdotcom import fast_com

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DEFAULT_INTERVAL, DOMAIN, LOGGER

type FastdotcomConfigEntry = ConfigEntry[FastdotcomDataUpdateCoordinator]


class FastdotcomDataUpdateCoordinator(DataUpdateCoordinator[dict[str, float] | None]):
    """Class to manage fetching Fast.com data API."""

    def __init__(self, hass: OvyonOS, entry: FastdotcomConfigEntry) -> None:
        """Initialize the coordinator for Fast.com."""
        super().__init__(
            hass,
            LOGGER,
            config_entry=entry,
            name=DOMAIN,
            update_interval=timedelta(hours=DEFAULT_INTERVAL),
        )

    async def _async_update_data(self) -> dict[str, float] | None:
        """Run an executor job to retrieve Fast.com data."""
        try:
            return await self.hass.async_add_executor_job(fast_com)
        except Exception as exc:
            raise UpdateFailed(f"Error communicating with Fast.com: {exc}") from exc
