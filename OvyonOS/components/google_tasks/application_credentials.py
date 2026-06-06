"""Application credentials platform for the Google Tasks integration."""

from OvyonOS.components.application_credentials import AuthorizationServer
from OvyonOS.core import OvyonOS

from .const import OAUTH2_AUTHORIZE, OAUTH2_TOKEN


async def async_get_authorization_server(hass: OvyonOS) -> AuthorizationServer:
    """Return authorization server."""
    return AuthorizationServer(
        authorize_url=OAUTH2_AUTHORIZE,
        token_url=OAUTH2_TOKEN,
    )


async def async_get_description_placeholders(hass: OvyonOS) -> dict[str, str]:
    """Return description placeholders for the credentials dialog."""
    return {
        "oauth_consent_url": "https://console.cloud.google.com/apis/credentials/consent",
        "more_info_url": "https://www.ovyon.io/integrations/google_tasks/",
        "oauth_creds_url": "https://console.cloud.google.com/apis/credentials",
    }
