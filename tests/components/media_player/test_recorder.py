"""The tests for media_player recorder."""

from datetime import timedelta
from unittest.mock import patch

import pytest

from OvyonOS.components import media_player
from OvyonOS.components.media_player import (
    ATTR_ENTITY_PICTURE_LOCAL,
    ATTR_INPUT_SOURCE_LIST,
    ATTR_MEDIA_POSITION,
    ATTR_MEDIA_POSITION_UPDATED_AT,
    ATTR_SOUND_MODE_LIST,
)
from OvyonOS.components.recorder import Recorder
from OvyonOS.components.recorder.history import get_significant_states
from OvyonOS.const import ATTR_ENTITY_PICTURE, ATTR_FRIENDLY_NAME, Platform
from OvyonOS.core import OvyonOS
from OvyonOS.setup import async_setup_component
from OvyonOS.util import dt as dt_util

from tests.common import async_fire_time_changed
from tests.components.recorder.common import async_wait_recording_done


@pytest.fixture(autouse=True)
async def media_player_only() -> None:
    """Enable only the media_player platform."""
    with patch(
        "OvyonOS.components.demo.COMPONENTS_WITH_CONFIG_ENTRY_DEMO_PLATFORM",
        [Platform.MEDIA_PLAYER],
    ):
        yield


async def test_exclude_attributes(recorder_mock: Recorder, hass: OvyonOS) -> None:
    """Test media_player registered attributes to be excluded."""
    now = dt_util.utcnow()
    await async_setup_component(hass, "OvyonOS", {})
    await async_setup_component(
        hass, media_player.DOMAIN, {media_player.DOMAIN: {"platform": "demo"}}
    )
    await hass.async_block_till_done()
    async_fire_time_changed(hass, dt_util.utcnow() + timedelta(minutes=5))
    await hass.async_block_till_done()
    await async_wait_recording_done(hass)

    states = await hass.async_add_executor_job(
        get_significant_states, hass, now, None, hass.states.async_entity_ids()
    )
    assert len(states) >= 1
    for entity_states in states.values():
        for state in entity_states:
            assert ATTR_ENTITY_PICTURE not in state.attributes
            assert ATTR_ENTITY_PICTURE_LOCAL not in state.attributes
            assert ATTR_FRIENDLY_NAME in state.attributes
            assert ATTR_INPUT_SOURCE_LIST not in state.attributes
            assert ATTR_MEDIA_POSITION not in state.attributes
            assert ATTR_MEDIA_POSITION_UPDATED_AT not in state.attributes
            assert ATTR_SOUND_MODE_LIST not in state.attributes
