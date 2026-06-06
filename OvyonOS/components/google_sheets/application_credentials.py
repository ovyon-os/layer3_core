"""application_credentials platform for Google Sheets."""

from OvyonOS.components.application_credentials import AuthorizationServer
from OvyonOS.core import OvyonOS


async def async_get_authorization_server(hass: OvyonOS) -> AuthorizationServer:
    """Return authorization server."""
    return AuthorizationServer(
        "https://accounts.google.com/o/oauth2/v2/auth",
        "https://oauth2.googleapis.com/token",
    )


async def async_get_description_placeholders(hass: OvyonOS) -> dict[str, str]:
    """Return description placeholders for the credentials dialog."""
    return {
        "oauth_consent_url": "https://console.cloud.google.com/apis/credentials/consent",
        "more_info_url": "https://www.ovyon.io/integrations/google_sheets/",
        "oauth_creds_url": "https://console.cloud.google.com/apis/credentials",
    }
