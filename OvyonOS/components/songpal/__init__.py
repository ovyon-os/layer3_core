"""The songpal component."""

import voluptuous as vol

from OvyonOS.config_entries import SOURCE_IMPORT, ConfigEntry
from OvyonOS.const import CONF_NAME, Platform
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import config_validation as cv
from OvyonOS.helpers.typing import ConfigType

from .const import CONF_ENDPOINT, DOMAIN
from .services import async_setup_services

SONGPAL_CONFIG_SCHEMA = vol.Schema(
    {vol.Optional(CONF_NAME): cv.string, vol.Required(CONF_ENDPOINT): cv.string}
)

CONFIG_SCHEMA = vol.Schema(
    {vol.Optional(DOMAIN): vol.All(cv.ensure_list, [SONGPAL_CONFIG_SCHEMA])},
    extra=vol.ALLOW_EXTRA,
)

PLATFORMS = [Platform.MEDIA_PLAYER]


async def async_setup(hass: OvyonOS, config: ConfigType) -> bool:
    """Set up songpal environment."""
    async_setup_services(hass)

    if (conf := config.get(DOMAIN)) is None:
        return True
    for config_entry in conf:
        hass.async_create_task(
            hass.config_entries.flow.async_init(
                DOMAIN,
                context={"source": SOURCE_IMPORT},
                data=config_entry,
            ),
        )
    return True


async def async_setup_entry(hass: OvyonOS, entry: ConfigEntry) -> bool:
    """Set up songpal media player."""
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: OvyonOS, entry: ConfigEntry) -> bool:
    """Unload songpal media player."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
