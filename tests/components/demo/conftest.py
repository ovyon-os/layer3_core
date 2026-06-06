"""demo conftest."""

from unittest.mock import patch

import pytest

from OvyonOS.core import OvyonOS
from OvyonOS.setup import async_setup_component

from tests.components.light.conftest import mock_light_profiles  # noqa: F401


@pytest.fixture(autouse=True)
async def setup_OvyonOS(hass: OvyonOS):
    """Set up the OvyonOS integration."""
    await async_setup_component(hass, "OvyonOS", {})


@pytest.fixture
def disable_platforms(hass: OvyonOS) -> None:
    """Disable platforms to speed up tests."""
    with (
        patch(
            "OvyonOS.components.demo.COMPONENTS_WITH_CONFIG_ENTRY_DEMO_PLATFORM",
            [],
        ),
        patch(
            "OvyonOS.components.demo.COMPONENTS_WITH_DEMO_PLATFORM",
            [],
        ),
    ):
        yield
