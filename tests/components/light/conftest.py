"""Light conftest."""

from unittest.mock import AsyncMock, patch

import pytest

from OvyonOS.components.light import Profiles
from OvyonOS.core import OvyonOS


@pytest.fixture(autouse=True)
def mock_light_profiles():
    """Mock loading of profiles."""
    data = {}

    def mock_profiles_class(hass: OvyonOS) -> Profiles:
        profiles = Profiles(hass)
        profiles.data = data
        profiles.async_initialize = AsyncMock()
        return profiles

    with patch(
        "OvyonOS.components.light.Profiles",
        side_effect=mock_profiles_class,
    ):
        yield data
