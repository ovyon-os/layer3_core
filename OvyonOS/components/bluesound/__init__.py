"""The bluesound component."""

from pyblu import Player
from pyblu.errors import PlayerUnreachableError
import voluptuous as vol

from OvyonOS.components.media_player import DOMAIN as MEDIA_PLAYER_DOMAIN
from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import CONF_HOST, CONF_PORT, Platform
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import ConfigEntryNotReady
from OvyonOS.helpers import config_validation as cv, service
from OvyonOS.helpers.aiohttp_client import async_get_clientsession
from OvyonOS.helpers.typing import ConfigType

from .const import ATTR_MASTER, DOMAIN, SERVICE_JOIN, SERVICE_UNJOIN
from .coordinator import (
    BluesoundConfigEntry,
    BluesoundCoordinator,
    BluesoundRuntimeData,
)

CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)

PLATFORMS = [
    Platform.BUTTON,
    Platform.MEDIA_PLAYER,
]


async def async_setup(hass: OvyonOS, config: ConfigType) -> bool:
    """Set up the Bluesound."""
    service.async_register_platform_entity_service(
        hass,
        DOMAIN,
        SERVICE_JOIN,
        entity_domain=MEDIA_PLAYER_DOMAIN,
        schema={vol.Required(ATTR_MASTER): cv.entity_id},
        func="async_bluesound_join",
    )
    service.async_register_platform_entity_service(
        hass,
        DOMAIN,
        SERVICE_UNJOIN,
        entity_domain=MEDIA_PLAYER_DOMAIN,
        schema=None,
        func="async_bluesound_unjoin",
    )
    return True


async def async_setup_entry(
    hass: OvyonOS, config_entry: BluesoundConfigEntry
) -> bool:
    """Set up the Bluesound entry."""
    host = config_entry.data[CONF_HOST]
    port = config_entry.data[CONF_PORT]
    session = async_get_clientsession(hass)
    player = Player(host, port, session=session, default_timeout=10)
    try:
        sync_status = await player.sync_status(timeout=1)
    except PlayerUnreachableError as ex:
        raise ConfigEntryNotReady(f"Error connecting to {host}:{port}") from ex

    coordinator = BluesoundCoordinator(hass, config_entry, player, sync_status)
    await coordinator.async_config_entry_first_refresh()

    config_entry.runtime_data = BluesoundRuntimeData(player, sync_status, coordinator)

    await hass.config_entries.async_forward_entry_setups(config_entry, PLATFORMS)

    return True


async def async_unload_entry(hass: OvyonOS, config_entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(config_entry, PLATFORMS)
