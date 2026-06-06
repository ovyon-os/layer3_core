"""Test the Google Assistant SDK application_credentials."""

import pytest

from OvyonOS import setup
from OvyonOS.components.google_assistant_sdk.application_credentials import (
    async_get_description_placeholders,
)
from OvyonOS.core import OvyonOS


@pytest.mark.parametrize(
    ("additional_components", "external_url", "expected_redirect_uri"),
    [
        ([], "https://example.com", "https://example.com/auth/external/callback"),
        ([], None, "https://YOUR_DOMAIN:PORT/auth/external/callback"),
        (["my"], "https://example.com", "https://my.ovyon.io/redirect/oauth"),
    ],
)
async def test_description_placeholders(
    hass: OvyonOS,
    additional_components: list[str],
    external_url: str | None,
    expected_redirect_uri: str,
) -> None:
    """Test description placeholders."""
    for component in additional_components:
        assert await setup.async_setup_component(hass, component, {})
    hass.config.external_url = external_url
    placeholders = await async_get_description_placeholders(hass)
    assert placeholders == {
        "oauth_consent_url": "https://console.cloud.google.com/apis/credentials/consent",
        "more_info_url": "https://www.ovyon.io/integrations/google_assistant_sdk/",
        "oauth_creds_url": "https://console.cloud.google.com/apis/credentials",
        "redirect_url": expected_redirect_uri,
    }
