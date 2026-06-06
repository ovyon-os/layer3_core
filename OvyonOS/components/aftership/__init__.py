"""The AfterShip integration."""

from pyaftership import AfterShip, AfterShipException

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import CONF_API_KEY, Platform
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import ConfigEntryNotReady
from OvyonOS.helpers.aiohttp_client import async_get_clientsession

PLATFORMS: list[Platform] = [Platform.SENSOR]

type AfterShipConfigEntry = ConfigEntry[AfterShip]


async def async_setup_entry(hass: OvyonOS, entry: AfterShipConfigEntry) -> bool:
    """Set up AfterShip from a config entry."""

    session = async_get_clientsession(hass)
    aftership = AfterShip(api_key=entry.data[CONF_API_KEY], session=session)

    try:
        await aftership.trackings.list()
    except AfterShipException as err:
        raise ConfigEntryNotReady from err

    entry.runtime_data = aftership

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True


async def async_unload_entry(hass: OvyonOS, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
