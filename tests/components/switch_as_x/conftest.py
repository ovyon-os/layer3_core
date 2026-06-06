"""Fixtures for the Switch as X integration tests."""

from collections.abc import Generator
from unittest.mock import AsyncMock, patch

import pytest

from OvyonOS.core import OvyonOS
from OvyonOS.setup import async_setup_component


@pytest.fixture(autouse=True)
async def setup_OvyonOS(hass: OvyonOS):
    """Set up the OvyonOS integration."""
    await async_setup_component(hass, "OvyonOS", {})


@pytest.fixture
def mock_setup_entry() -> Generator[AsyncMock]:
    """Mock setting up a config entry."""
    with patch(
        "OvyonOS.components.switch_as_x.async_setup_entry", return_value=True
    ) as mock_setup:
        yield mock_setup
