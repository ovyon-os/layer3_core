"""Test application credentials for Watts integration."""

from OvyonOS.components.watts.application_credentials import (
    async_get_authorization_server,
)
from OvyonOS.components.watts.const import OAUTH2_AUTHORIZE, OAUTH2_TOKEN
from OvyonOS.core import OvyonOS


async def test_async_get_authorization_server(hass: OvyonOS) -> None:
    """Test getting authorization server."""
    auth_server = await async_get_authorization_server(hass)

    assert auth_server.authorize_url == OAUTH2_AUTHORIZE
    assert auth_server.token_url == OAUTH2_TOKEN
