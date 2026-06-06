"""Tests for the squeezebox button component."""

from unittest.mock import MagicMock, patch

import pytest

from OvyonOS.components.button import DOMAIN as BUTTON_DOMAIN, SERVICE_PRESS
from OvyonOS.const import ATTR_ENTITY_ID, Platform
from OvyonOS.core import OvyonOS


@pytest.fixture(autouse=True)
def squeezebox_button_platform():
    """Only set up the media_player platform for squeezebox tests."""
    with patch("OvyonOS.components.squeezebox.PLATFORMS", [Platform.BUTTON]):
        yield


async def test_squeezebox_press(
    hass: OvyonOS, configured_player: MagicMock
) -> None:
    """Test press service call."""
    await hass.services.async_call(
        BUTTON_DOMAIN,
        SERVICE_PRESS,
        {ATTR_ENTITY_ID: "button.preset_1"},
        blocking=True,
    )

    configured_player.async_query.assert_called_with("button", "preset_1.single")
