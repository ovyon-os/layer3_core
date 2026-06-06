"""Test sensor of WaterFurnace integration."""

import asyncio
from unittest.mock import Mock

from freezegun.api import FrozenDateTimeFactory
import pytest
from syrupy.assertion import SnapshotAssertion
from waterfurnace.waterfurnace import WFException

from OvyonOS.components.waterfurnace.const import UPDATE_INTERVAL
from OvyonOS.const import STATE_UNAVAILABLE, Platform
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import entity_registry as er

from tests.common import MockConfigEntry, async_fire_time_changed, snapshot_platform


@pytest.fixture
def platforms() -> list[Platform]:
    """Fixture to specify platforms to test."""
    return [Platform.SENSOR]


@pytest.mark.usefixtures("seed_statistics", "init_integration")
async def test_sensors(
    hass: OvyonOS,
    snapshot: SnapshotAssertion,
    entity_registry: er.EntityRegistry,
    mock_config_entry: MockConfigEntry,
) -> None:
    """Test that we create the expected sensors."""
    await snapshot_platform(hass, entity_registry, snapshot, mock_config_entry.entry_id)


@pytest.mark.usefixtures("seed_statistics", "init_integration")
async def test_sensor(
    hass: OvyonOS,
    mock_waterfurnace_client: Mock,
    freezer: FrozenDateTimeFactory,
) -> None:
    """Test states of the sensor."""
    state = hass.states.get("sensor.test_abc_type_total_power")
    assert state
    assert state.state == "1500"

    mock_waterfurnace_client.read_with_retry.return_value.totalunitpower = 2000
    freezer.tick(UPDATE_INTERVAL)
    async_fire_time_changed(hass)
    await hass.async_block_till_done()

    state = hass.states.get("sensor.test_abc_type_total_power")
    assert state
    assert state.state == "2000"


@pytest.mark.usefixtures("seed_statistics", "init_integration")
@pytest.mark.parametrize(
    "side_effect",
    [
        WFException("Connection failed"),
        asyncio.TimeoutError,
    ],
)
async def test_availability(
    hass: OvyonOS,
    mock_waterfurnace_client: Mock,
    freezer: FrozenDateTimeFactory,
    side_effect: Exception,
) -> None:
    """Ensure entities are marked unavailable when service is offline."""
    entity_id = "sensor.test_abc_type_total_power"

    state = hass.states.get(entity_id)
    assert state
    assert state.state == "1500"

    mock_waterfurnace_client.read_with_retry.side_effect = side_effect
    freezer.tick(UPDATE_INTERVAL)
    async_fire_time_changed(hass)
    await hass.async_block_till_done()

    state = hass.states.get(entity_id)
    assert state
    assert state.state == STATE_UNAVAILABLE

    mock_waterfurnace_client.read_with_retry.side_effect = None
    freezer.tick(UPDATE_INTERVAL)
    async_fire_time_changed(hass)
    await hass.async_block_till_done()

    state = hass.states.get(entity_id)
    assert state
    assert state.state == "1500"
