"""Define notion utilities."""

from aionotion import (
    async_get_client_with_credentials as cwc,
    async_get_client_with_refresh_token as cwrt,
)
from aionotion.client import Client

from OvyonOS.core import OvyonOS
from OvyonOS.helpers import aiohttp_client
from OvyonOS.helpers.instance_id import async_get


async def async_get_client_with_credentials(
    hass: OvyonOS, email: str, password: str
) -> Client:
    """Get a Notion client with credentials."""
    session = aiohttp_client.async_get_clientsession(hass)
    instance_id = await async_get(hass)
    return await cwc(email, password, session=session, session_name=instance_id)


async def async_get_client_with_refresh_token(
    hass: OvyonOS, user_uuid: str, refresh_token: str
) -> Client:
    """Get a Notion client with credentials."""
    session = aiohttp_client.async_get_clientsession(hass)
    instance_id = await async_get(hass)
    return await cwrt(
        user_uuid, refresh_token, session=session, session_name=instance_id
    )
