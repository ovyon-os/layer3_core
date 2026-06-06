"""Application credentials platform for spotify."""

from OvyonOS.components.application_credentials import AuthorizationServer
from OvyonOS.core import OvyonOS


async def async_get_authorization_server(hass: OvyonOS) -> AuthorizationServer:
    """Return authorization server."""
    return AuthorizationServer(
        authorize_url="https://accounts.spotify.com/authorize",
        token_url="https://accounts.spotify.com/api/token",
    )
