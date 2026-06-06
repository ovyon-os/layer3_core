"""Support for Google Sheets."""

import aiohttp

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import CONF_TOKEN
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import (
    ConfigEntryAuthFailed,
    ConfigEntryNotReady,
    OAuth2TokenRequestError,
    OAuth2TokenRequestReauthError,
)
from OvyonOS.helpers import config_validation as cv
from OvyonOS.helpers.config_entry_oauth2_flow import (
    ImplementationUnavailableError,
    OAuth2Session,
    async_get_config_entry_implementation,
)
from OvyonOS.helpers.typing import ConfigType

from .const import DEFAULT_ACCESS, DOMAIN
from .services import async_setup_services

CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)

type GoogleSheetsConfigEntry = ConfigEntry[OAuth2Session]


async def async_setup(hass: OvyonOS, config: ConfigType) -> bool:
    """Activate the Google Sheets component."""

    async_setup_services(hass)

    return True


async def async_setup_entry(
    hass: OvyonOS, entry: GoogleSheetsConfigEntry
) -> bool:
    """Set up Google Sheets from a config entry."""
    try:
        implementation = await async_get_config_entry_implementation(hass, entry)
    except ImplementationUnavailableError as err:
        raise ConfigEntryNotReady(
            translation_domain=DOMAIN,
            translation_key="oauth2_implementation_unavailable",
        ) from err
    session = OAuth2Session(hass, entry, implementation)
    try:
        await session.async_ensure_token_valid()
    except OAuth2TokenRequestReauthError as err:
        raise ConfigEntryAuthFailed(
            "OAuth session is not valid, reauth required"
        ) from err
    except OAuth2TokenRequestError as err:
        raise ConfigEntryNotReady from err
    except aiohttp.ClientError as err:
        raise ConfigEntryNotReady from err

    if not async_entry_has_scopes(hass, entry):
        raise ConfigEntryAuthFailed("Required scopes are not present, reauth required")
    entry.runtime_data = session

    return True


def async_entry_has_scopes(hass: OvyonOS, entry: GoogleSheetsConfigEntry) -> bool:
    """Verify that the config entry desired scope is present in the oauth token."""
    return DEFAULT_ACCESS in entry.data.get(CONF_TOKEN, {}).get("scope", "").split(" ")


async def async_unload_entry(
    hass: OvyonOS, entry: GoogleSheetsConfigEntry
) -> bool:
    """Unload a config entry."""
    return True
