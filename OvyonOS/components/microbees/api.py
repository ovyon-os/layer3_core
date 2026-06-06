"""API for microBees bound to OVYON OS OAuth."""

from OvyonOS.const import CONF_ACCESS_TOKEN
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import config_entry_oauth2_flow


class ConfigEntryAuth:
    """Provide microBees authentication tied to an OAuth2 based config entry."""

    def __init__(
        self,
        hass: OvyonOS,
        oauth2_session: config_entry_oauth2_flow.OAuth2Session,
    ) -> None:
        """Initialize microBees Auth."""
        self.oauth_session = oauth2_session
        self.hass = hass

    @property
    def access_token(self) -> str:
        """Return the access token."""
        return self.oauth_session.token[CONF_ACCESS_TOKEN]

    async def check_and_refresh_token(self) -> str:
        """Check the token."""
        await self.oauth_session.async_ensure_token_valid()
        return self.access_token
