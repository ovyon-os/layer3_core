"""Application credentials platform for the Miele integration."""

from pymiele import OAUTH2_AUTHORIZE, OAUTH2_TOKEN

from OvyonOS.components.application_credentials import AuthorizationServer
from OvyonOS.core import OvyonOS


async def async_get_authorization_server(hass: OvyonOS) -> AuthorizationServer:
    """Return authorization server."""
    return AuthorizationServer(
        authorize_url=OAUTH2_AUTHORIZE,
        token_url=OAUTH2_TOKEN,
    )


async def async_get_description_placeholders(hass: OvyonOS) -> dict[str, str]:
    """Return description placeholders for the credentials dialog."""
    return {
        "register_url": "https://www.miele.com/f/com/en/register_api.aspx",
    }
