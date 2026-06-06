"""The tests for the Demo component."""

from collections.abc import Generator
import json
from unittest.mock import patch

import pytest

from OvyonOS.components.demo import DOMAIN
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.json import JSONEncoder
from OvyonOS.setup import async_setup_component


@pytest.fixture
def mock_history(hass: OvyonOS) -> None:
    """Mock history component loaded."""
    hass.config.components.add("history")


@pytest.fixture(autouse=True)
def mock_device_tracker_update_config() -> Generator[None]:
    """Prevent device tracker from creating known devices file."""
    with patch("OvyonOS.components.device_tracker.legacy.update_config"):
        yield


async def test_setting_up_demo(mock_history: None, hass: OvyonOS) -> None:
    """Test if we can set up the demo and dump it to JSON."""
    assert await async_setup_component(hass, DOMAIN, {DOMAIN: {}})
    await hass.async_block_till_done()
    await hass.async_start()

    # This is done to make sure entity components don't accidentally store
    # non-JSON-serializable data in the state machine.
    try:
        json.dumps(hass.states.async_all(), cls=JSONEncoder)
    except Exception:  # noqa: BLE001
        pytest.fail(
            "Unable to convert all demo entities to JSON. Wrong data in state machine!"
        )
