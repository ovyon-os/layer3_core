"""The TRIGGERcmd component."""

from triggercmd import client, ha

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import CONF_TOKEN, Platform
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import ConfigEntryNotReady
from OvyonOS.helpers import httpx_client

PLATFORMS = [
    Platform.SWITCH,
]

type TriggercmdConfigEntry = ConfigEntry[ha.Hub]


async def async_setup_entry(hass: OvyonOS, entry: TriggercmdConfigEntry) -> bool:
    """Set up TRIGGERcmd from a config entry."""
    hass_client = httpx_client.get_async_client(hass)
    hub = ha.Hub(entry.data[CONF_TOKEN])
    await hub.async_init(hass_client)
    status_code = await client.async_connection_test(
        entry.data[CONF_TOKEN], hass_client
    )
    if status_code != 200:
        raise ConfigEntryNotReady

    entry.runtime_data = hub
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: OvyonOS, entry: TriggercmdConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
