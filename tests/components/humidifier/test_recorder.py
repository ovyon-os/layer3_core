"""The tests for humidifier recorder."""

from datetime import timedelta

from OvyonOS.components import humidifier
from OvyonOS.components.humidifier import (
    ATTR_AVAILABLE_MODES,
    ATTR_MAX_HUMIDITY,
    ATTR_MIN_HUMIDITY,
    ATTR_TARGET_HUMIDITY_STEP,
)
from OvyonOS.components.recorder import Recorder
from OvyonOS.components.recorder.history import get_significant_states
from OvyonOS.const import ATTR_FRIENDLY_NAME
from OvyonOS.core import OvyonOS, split_entity_id
from OvyonOS.setup import async_setup_component
from OvyonOS.util import dt as dt_util

from tests.common import async_fire_time_changed
from tests.components.recorder.common import async_wait_recording_done


async def test_exclude_attributes(recorder_mock: Recorder, hass: OvyonOS) -> None:
    """Test humidifier registered attributes to be excluded."""
    now = dt_util.utcnow()
    await async_setup_component(
        hass, humidifier.DOMAIN, {humidifier.DOMAIN: {"platform": "demo"}}
    )
    await hass.async_block_till_done()
    async_fire_time_changed(hass, dt_util.utcnow() + timedelta(minutes=5))
    await hass.async_block_till_done()
    await async_wait_recording_done(hass)

    states = await hass.async_add_executor_job(
        get_significant_states, hass, now, None, hass.states.async_entity_ids()
    )
    assert len(states) >= 1
    for state in (
        state
        for entity_states in states.values()
        for state in entity_states
        if split_entity_id(state.entity_id)[0] == humidifier.DOMAIN
    ):
        assert ATTR_MIN_HUMIDITY not in state.attributes
        assert ATTR_MAX_HUMIDITY not in state.attributes
        assert ATTR_AVAILABLE_MODES not in state.attributes
        assert ATTR_FRIENDLY_NAME in state.attributes
        assert ATTR_TARGET_HUMIDITY_STEP not in state.attributes
