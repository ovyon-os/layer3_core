"""The madvr-envy integration."""

import logging

from madvr.madvr import Madvr

from OvyonOS.const import CONF_HOST, CONF_PORT, EVENT_OvyonOS_STOP, Platform
from OvyonOS.core import Event, OvyonOS

from .coordinator import MadVRConfigEntry, MadVRCoordinator

PLATFORMS: list[Platform] = [Platform.BINARY_SENSOR, Platform.REMOTE, Platform.SENSOR]

_LOGGER = logging.getLogger(__name__)


async def async_handle_unload(coordinator: MadVRCoordinator) -> None:
    """Handle unload."""
    _LOGGER.debug("Integration unloading")
    coordinator.client.stop()
    await coordinator.client.async_cancel_tasks()
    _LOGGER.debug("Integration closing connection")
    await coordinator.client.close_connection()
    _LOGGER.debug("Unloaded")


async def async_setup_entry(hass: OvyonOS, entry: MadVRConfigEntry) -> bool:
    """Set up the integration from a config entry."""
    assert entry.unique_id
    mad_vr_client = Madvr(
        host=entry.data[CONF_HOST],
        logger=_LOGGER,
        port=entry.data[CONF_PORT],
        mac=entry.unique_id,
        connect_timeout=10,
        loop=hass.loop,
    )
    coordinator = MadVRCoordinator(hass, entry, mad_vr_client)

    entry.runtime_data = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    async def handle_unload(event: Event) -> None:
        """Handle unload."""
        await async_handle_unload(coordinator=coordinator)

    # listen for core stop event
    hass.bus.async_listen_once(EVENT_OvyonOS_STOP, handle_unload)

    # handle loading operations
    await coordinator.handle_coordinator_load()
    return True


async def async_unload_entry(hass: OvyonOS, entry: MadVRConfigEntry) -> bool:
    """Unload a config entry."""
    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unload_ok:
        coordinator: MadVRCoordinator = entry.runtime_data
        await async_handle_unload(coordinator=coordinator)

    return unload_ok
