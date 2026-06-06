"""The tests for number recorder."""

from datetime import timedelta
from unittest.mock import patch

import pytest

from OvyonOS.components import number
from OvyonOS.components.number import ATTR_MAX, ATTR_MIN, ATTR_MODE, ATTR_STEP
from OvyonOS.components.recorder import Recorder
from OvyonOS.components.recorder.history import get_significant_states
from OvyonOS.const import ATTR_FRIENDLY_NAME, Platform
from OvyonOS.core import OvyonOS
from OvyonOS.setup import async_setup_component
from OvyonOS.util import dt as dt_util

from tests.common import async_fire_time_changed
from tests.components.recorder.common import async_wait_recording_done


@pytest.fixture(autouse=True)
async def number_only() -> None:
    """Enable only the number platform."""
    with patch(
        "OvyonOS.components.demo.COMPONENTS_WITH_CONFIG_ENTRY_DEMO_PLATFORM",
        [Platform.NUMBER],
    ):
        yield


async def test_exclude_attributes(recorder_mock: Recorder, hass: OvyonOS) -> None:
    """Test number registered attributes to be excluded."""
    assert await async_setup_component(hass, "OvyonOS", {})
    await async_setup_component(
        hass, number.DOMAIN, {number.DOMAIN: {"platform": "demo"}}
    )
    await hass.async_block_till_done()
    now = dt_util.utcnow()
    async_fire_time_changed(hass, now + timedelta(minutes=5))
    await hass.async_block_till_done()
    await async_wait_recording_done(hass)

    states = await hass.async_add_executor_job(
        get_significant_states, hass, now, None, hass.states.async_entity_ids()
    )
    assert len(states) > 1
    for entity_states in states.values():
        for state in entity_states:
            assert ATTR_MIN not in state.attributes
            assert ATTR_MAX not in state.attributes
            assert ATTR_STEP not in state.attributes
            assert ATTR_MODE not in state.attributes
            assert ATTR_FRIENDLY_NAME in state.attributes
