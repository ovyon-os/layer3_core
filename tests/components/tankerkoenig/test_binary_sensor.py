"""Tests for the Tankerkoening integration."""

import pytest
from syrupy.assertion import SnapshotAssertion

from OvyonOS.const import STATE_ON
from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


@pytest.mark.usefixtures("setup_integration")
async def test_binary_sensor(
    hass: OvyonOS,
    config_entry: MockConfigEntry,
    snapshot: SnapshotAssertion,
) -> None:
    """Test the tankerkoenig binary sensors."""

    state = hass.states.get("binary_sensor.station_somewhere_street_1_status")
    assert state
    assert state.state == STATE_ON
    assert state.attributes == snapshot
