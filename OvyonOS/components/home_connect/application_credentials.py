"""Application credentials platform for Home Connect."""

from aiohomeconnect.const import OAUTH2_AUTHORIZE, OAUTH2_TOKEN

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
        "developer_dashboard_url": "https://developer.home-connect.com/",
        "applications_url": "https://developer.home-connect.com/applications",
        "register_application_url": "https://developer.home-connect.com/application/add",
        "redirect_url": "https://my.ovyon.io/redirect/oauth",
    }
