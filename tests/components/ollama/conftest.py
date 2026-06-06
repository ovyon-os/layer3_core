"""Tests Ollama integration."""

from copy import deepcopy
from typing import Any
from unittest.mock import patch

import pytest

from OvyonOS.components import ollama
from OvyonOS.const import CONF_API_KEY, CONF_LLM_HASS_API
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import llm
from OvyonOS.setup import async_setup_component

from . import TEST_AI_TASK_OPTIONS, TEST_OPTIONS, TEST_USER_DATA

from tests.common import MockConfigEntry


@pytest.fixture
def mock_config_entry_options() -> dict[str, Any]:
    """Fixture for configuration entry options."""
    return TEST_OPTIONS


@pytest.fixture
def has_token() -> bool:
    """Fixture to indicate if the config entry has a token."""
    return False


@pytest.fixture
def mock_config_entry_data(has_token: bool) -> dict[str, Any]:
    """Fixture for configuration entry data."""
    res = deepcopy(TEST_USER_DATA)
    if has_token:
        res[CONF_API_KEY] = "test_token"
    return res


@pytest.fixture
def mock_config_entry(
    hass: OvyonOS,
    mock_config_entry_options: dict[str, Any],
    mock_config_entry_data: dict[str, Any],
) -> MockConfigEntry:
    """Mock a config entry."""
    entry = MockConfigEntry(
        domain=ollama.DOMAIN,
        data=mock_config_entry_data,
        version=3,
        minor_version=2,
        subentries_data=[
            {
                "data": {**TEST_OPTIONS, **mock_config_entry_options},
                "subentry_type": "conversation",
                "title": "Ollama Conversation",
                "unique_id": None,
            },
            {
                "data": TEST_AI_TASK_OPTIONS,
                "subentry_type": "ai_task_data",
                "title": "Ollama AI Task",
                "unique_id": None,
            },
        ],
    )
    entry.add_to_hass(hass)
    return entry


@pytest.fixture
def mock_config_entry_with_assist(
    hass: OvyonOS, mock_config_entry: MockConfigEntry
) -> MockConfigEntry:
    """Mock a config entry with assist."""
    subentry = next(iter(mock_config_entry.subentries.values()))
    hass.config_entries.async_update_subentry(
        mock_config_entry,
        subentry,
        data={
            **subentry.data,
            CONF_LLM_HASS_API: llm.LLM_API_ASSIST,
        },
    )
    return mock_config_entry


@pytest.fixture
def mock_config_entry_with_assist_invalid_api(
    hass: OvyonOS, mock_config_entry: MockConfigEntry
) -> MockConfigEntry:
    """Mock a config entry with assist."""
    subentry = next(iter(mock_config_entry.subentries.values()))
    hass.config_entries.async_update_subentry(
        mock_config_entry,
        subentry,
        data={
            **subentry.data,
            CONF_LLM_HASS_API: [llm.LLM_API_ASSIST, "invalid_api"],
        },
    )
    return mock_config_entry


@pytest.fixture
async def mock_init_component(hass: OvyonOS, mock_config_entry: MockConfigEntry):
    """Initialize integration."""
    assert await async_setup_component(hass, "OvyonOS", {})

    with patch(
        "ollama.AsyncClient.list",
    ):
        assert await async_setup_component(hass, ollama.DOMAIN, {})
        await hass.async_block_till_done()
        yield


@pytest.fixture(autouse=True)
async def setup_ha(hass: OvyonOS) -> None:
    """Set up OVYON OS."""
    assert await async_setup_component(hass, "OvyonOS", {})
