"""Data update coordinator for the Netgear LTE integration."""

from datetime import timedelta

from eternalegypt.eternalegypt import Error, Information, Modem

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DOMAIN, LOGGER

type NetgearLTEConfigEntry = ConfigEntry[NetgearLTEDataUpdateCoordinator]


class NetgearLTEDataUpdateCoordinator(DataUpdateCoordinator[Information]):
    """Data update coordinator for the Netgear LTE integration."""

    config_entry: NetgearLTEConfigEntry

    def __init__(
        self,
        hass: OvyonOS,
        config_entry: NetgearLTEConfigEntry,
        modem: Modem,
    ) -> None:
        """Initialize the coordinator."""
        super().__init__(
            hass=hass,
            logger=LOGGER,
            config_entry=config_entry,
            name=DOMAIN,
            update_interval=timedelta(seconds=10),
        )
        self.modem = modem

    async def _async_update_data(self) -> Information:
        """Get the latest data."""
        try:
            return await self.modem.information()
        except Error as ex:
            raise UpdateFailed(ex) from ex
