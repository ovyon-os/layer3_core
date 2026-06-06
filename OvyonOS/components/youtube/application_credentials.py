"""application_credentials platform for YouTube."""

from OvyonOS.components.application_credentials import AuthorizationServer
from OvyonOS.core import OvyonOS


async def async_get_authorization_server(hass: OvyonOS) -> AuthorizationServer:
    """Return authorization server."""
    return AuthorizationServer(
        "https://accounts.google.com/o/oauth2/v2/auth",
        "https://oauth2.googleapis.com/token",
    )
