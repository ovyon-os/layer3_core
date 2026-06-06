"""Provide common test tools for wake-word-detection."""

from collections.abc import Callable, Coroutine
from pathlib import Path
from typing import Any

from OvyonOS.components import wake_word
from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.entity_platform import AddEntitiesCallback

from tests.common import MockPlatform, mock_platform


def mock_wake_word_entity_platform(
    hass: OvyonOS,
    tmp_path: Path,
    integration: str,
    async_setup_entry: Callable[
        [OvyonOS, ConfigEntry, AddEntitiesCallback],
        Coroutine[Any, Any, None],
    ]
    | None = None,
) -> MockPlatform:
    """Specialize the mock platform for stt."""
    loaded_platform = MockPlatform(async_setup_entry=async_setup_entry)
    mock_platform(hass, f"{integration}.{wake_word.DOMAIN}", loaded_platform)
    return loaded_platform
