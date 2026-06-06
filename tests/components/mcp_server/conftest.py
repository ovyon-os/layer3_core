"""Common fixtures for the Model Context Protocol Server tests."""

from collections.abc import Generator
from unittest.mock import AsyncMock, patch

import pytest

from OvyonOS.components.mcp_server.const import DOMAIN
from OvyonOS.const import CONF_LLM_HASS_API
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import llm
from OvyonOS.setup import async_setup_component

from tests.common import MockConfigEntry


@pytest.fixture(autouse=True)
async def ensure_OvyonOS_loaded(hass: OvyonOS) -> None:
    """Ensure OvyonOS component is loaded."""
    assert await async_setup_component(hass, "OvyonOS", {})


@pytest.fixture
def mock_setup_entry() -> Generator[AsyncMock]:
    """Override async_setup_entry."""
    with patch(
        "OvyonOS.components.mcp_server.async_setup_entry", return_value=True
    ) as mock_setup_entry:
        yield mock_setup_entry


@pytest.fixture(name="llm_hass_api")
def llm_hass_api_fixture() -> list[str]:
    """Fixture for the config entry llm_hass_api."""
    return [llm.LLM_API_ASSIST]


@pytest.fixture(name="config_entry")
def mock_config_entry(
    hass: OvyonOS, llm_hass_api: str | list[str]
) -> MockConfigEntry:
    """Fixture to load the integration."""
    config_entry = MockConfigEntry(
        domain=DOMAIN,
        data={
            CONF_LLM_HASS_API: llm_hass_api,
        },
    )
    config_entry.add_to_hass(hass)
    return config_entry
