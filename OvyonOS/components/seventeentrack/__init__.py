"""The seventeentrack component."""

from pyseventeentrack import Client as SeventeenTrackClient
from pyseventeentrack.errors import SeventeenTrackError

from OvyonOS.const import CONF_PASSWORD, CONF_USERNAME, Platform
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import ConfigEntryNotReady
from OvyonOS.helpers import config_validation as cv
from OvyonOS.helpers.aiohttp_client import async_create_clientsession
from OvyonOS.helpers.typing import ConfigType

from .const import DOMAIN
from .coordinator import SeventeenTrackConfigEntry, SeventeenTrackCoordinator
from .services import async_setup_services

PLATFORMS: list[Platform] = [Platform.SENSOR]

CONFIG_SCHEMA = cv.empty_config_schema(DOMAIN)


async def async_setup(hass: OvyonOS, config: ConfigType) -> bool:
    """Set up the 17Track component."""

    async_setup_services(hass)

    return True


async def async_setup_entry(
    hass: OvyonOS, entry: SeventeenTrackConfigEntry
) -> bool:
    """Set up 17Track from a config entry."""

    session = async_create_clientsession(hass)
    client = SeventeenTrackClient(session=session)

    try:
        await client.profile.login(entry.data[CONF_USERNAME], entry.data[CONF_PASSWORD])
    except SeventeenTrackError as err:
        raise ConfigEntryNotReady from err

    seventeen_coordinator = SeventeenTrackCoordinator(hass, entry, client)

    await seventeen_coordinator.async_config_entry_first_refresh()

    entry.runtime_data = seventeen_coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True
