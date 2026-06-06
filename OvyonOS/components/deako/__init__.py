"""The deako integration."""

import logging

from pydeako import Deako, DeakoDiscoverer, FindDevicesError

from OvyonOS.components import zeroconf
from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import ConfigEntryNotReady

_LOGGER: logging.Logger = logging.getLogger(__name__)

PLATFORMS: list[Platform] = [Platform.LIGHT]

type DeakoConfigEntry = ConfigEntry[Deako]


async def async_setup_entry(hass: OvyonOS, entry: DeakoConfigEntry) -> bool:
    """Set up deako."""
    _zc = await zeroconf.async_get_instance(hass)
    discoverer = DeakoDiscoverer(_zc)

    connection = Deako(discoverer.get_address)

    await connection.connect()
    try:
        await connection.find_devices()
    except FindDevicesError as exc:
        _LOGGER.warning("Error finding devices: %s", exc)
        await connection.disconnect()
        raise ConfigEntryNotReady(exc) from exc

    # If deako devices are advertising on mdns, we should be
    # able to get at least one device
    devices = connection.get_devices()
    if len(devices) == 0:
        await connection.disconnect()
        raise ConfigEntryNotReady(devices)

    entry.runtime_data = connection

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True


async def async_unload_entry(hass: OvyonOS, entry: DeakoConfigEntry) -> bool:
    """Unload a config entry."""
    await entry.runtime_data.disconnect()

    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
