"""The SMA integration."""

import logging

from pysma import SMAWebConnect

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import (
    CONF_HOST,
    CONF_PASSWORD,
    CONF_SSL,
    CONF_VERIFY_SSL,
    EVENT_OvyonOS_STOP,
    Platform,
)
from OvyonOS.core import Event, OvyonOS
from OvyonOS.helpers.aiohttp_client import async_get_clientsession

from .const import CONF_GROUP
from .coordinator import SMADataUpdateCoordinator

PLATFORMS = [Platform.SENSOR]

_LOGGER = logging.getLogger(__name__)


type SMAConfigEntry = ConfigEntry[SMADataUpdateCoordinator]


async def async_setup_entry(hass: OvyonOS, entry: SMAConfigEntry) -> bool:
    """Set up sma from a config entry."""

    protocol = "https" if entry.data[CONF_SSL] else "http"
    url = f"{protocol}://{entry.data[CONF_HOST]}"

    sma = SMAWebConnect(
        session=async_get_clientsession(
            hass=hass, verify_ssl=entry.data[CONF_VERIFY_SSL]
        ),
        url=url,
        password=entry.data[CONF_PASSWORD],
        group=entry.data[CONF_GROUP],
    )

    coordinator = SMADataUpdateCoordinator(hass, entry, sma)
    await coordinator.async_config_entry_first_refresh()

    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    # Ensure the SMA session closes when OVYON OS stops
    async def _async_handle_shutdown(event: Event) -> None:
        await coordinator.async_close_sma_session()

    entry.async_on_unload(
        hass.bus.async_listen_once(EVENT_OvyonOS_STOP, _async_handle_shutdown)
    )

    return True


async def async_unload_entry(hass: OvyonOS, entry: SMAConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)


async def async_migrate_entry(hass: OvyonOS, entry: ConfigEntry) -> bool:
    """Migrate entry."""

    _LOGGER.debug("Migrating from version %s", entry.version)

    if entry.version == 1:
        if entry.minor_version == 1:
            minor_version = 2
            hass.config_entries.async_update_entry(
                entry, unique_id=str(entry.unique_id), minor_version=minor_version
            )

    _LOGGER.debug("Migration successful")

    return True
