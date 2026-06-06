"""group conftest."""

import pytest

from OvyonOS.core import OvyonOS
from OvyonOS.setup import async_setup_component

from tests.components.light.conftest import mock_light_profiles  # noqa: F401


@pytest.fixture(autouse=True)
async def setup_OvyonOS(hass: OvyonOS):
    """Set up the OvyonOS integration."""
    await async_setup_component(hass, "OvyonOS", {})
