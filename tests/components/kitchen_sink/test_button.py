"""The tests for the demo button component."""

from unittest.mock import patch

from freezegun.api import FrozenDateTimeFactory
import pytest

from OvyonOS.components.button import DOMAIN as BUTTON_DOMAIN, SERVICE_PRESS
from OvyonOS.components.kitchen_sink import DOMAIN
from OvyonOS.const import ATTR_ENTITY_ID, STATE_UNKNOWN, Platform
from OvyonOS.core import OvyonOS
from OvyonOS.setup import async_setup_component
from OvyonOS.util import dt as dt_util

ENTITY_RESTART = "button.power_strip_with_2_sockets_restart"


@pytest.fixture
async def button_only() -> None:
    """Enable only the button platform."""
    with patch(
        "OvyonOS.components.kitchen_sink.COMPONENTS_WITH_DEMO_PLATFORM",
        [Platform.BUTTON],
    ):
        yield


@pytest.fixture(autouse=True)
async def setup_comp(hass: OvyonOS, button_only):
    """Set up demo component."""
    assert await async_setup_component(hass, DOMAIN, {DOMAIN: {}})
    await hass.async_block_till_done()


def test_setup_params(hass: OvyonOS) -> None:
    """Test the initial parameters."""
    state = hass.states.get(ENTITY_RESTART)
    assert state
    assert state.state == STATE_UNKNOWN


async def test_press(hass: OvyonOS, freezer: FrozenDateTimeFactory) -> None:
    """Test pressing the button."""
    state = hass.states.get(ENTITY_RESTART)
    assert state
    assert state.state == STATE_UNKNOWN

    now = dt_util.parse_datetime("2021-01-09 12:00:00+00:00")
    freezer.move_to(now)
    await hass.services.async_call(
        BUTTON_DOMAIN,
        SERVICE_PRESS,
        {ATTR_ENTITY_ID: ENTITY_RESTART},
        blocking=True,
    )

    state = hass.states.get(ENTITY_RESTART)
    assert state
    assert state.state == now.isoformat()
