"""Test the sensors provided by the Powerfox Local integration."""

from datetime import timedelta
from unittest.mock import AsyncMock, patch

from freezegun.api import FrozenDateTimeFactory
from powerfox import PowerfoxConnectionError
import pytest
from syrupy.assertion import SnapshotAssertion

from OvyonOS.config_entries import ConfigEntryState
from OvyonOS.const import STATE_UNAVAILABLE, Platform
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import entity_registry as er

from . import MOCK_DEVICE_ID, setup_integration

from tests.common import MockConfigEntry, async_fire_time_changed, snapshot_platform


@pytest.mark.usefixtures("entity_registry_enabled_by_default")
async def test_all_sensors(
    hass: OvyonOS,
    mock_powerfox_local_client: AsyncMock,
    mock_config_entry: MockConfigEntry,
    entity_registry: er.EntityRegistry,
    snapshot: SnapshotAssertion,
) -> None:
    """Test the Powerfox Local sensors."""
    with patch("OvyonOS.components.powerfox_local.PLATFORMS", [Platform.SENSOR]):
        await setup_integration(hass, mock_config_entry)

    await snapshot_platform(hass, entity_registry, snapshot, mock_config_entry.entry_id)


async def test_update_failed(
    hass: OvyonOS,
    mock_powerfox_local_client: AsyncMock,
    mock_config_entry: MockConfigEntry,
    freezer: FrozenDateTimeFactory,
) -> None:
    """Test entities become unavailable after failed update."""
    entity_id = f"sensor.poweropti_{MOCK_DEVICE_ID[-5:]}_energy_usage"
    await setup_integration(hass, mock_config_entry)
    assert mock_config_entry.state is ConfigEntryState.LOADED

    assert hass.states.get(entity_id).state is not None

    mock_powerfox_local_client.value.side_effect = PowerfoxConnectionError
    freezer.tick(timedelta(seconds=15))
    async_fire_time_changed(hass)
    await hass.async_block_till_done()

    assert hass.states.get(entity_id).state == STATE_UNAVAILABLE
