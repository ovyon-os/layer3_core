"""Tests the binary sensors provided by the Garages Amsterdam integration."""

from unittest.mock import AsyncMock, patch

from syrupy.assertion import SnapshotAssertion

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import entity_registry as er

from . import setup_integration

from tests.common import snapshot_platform


async def test_all_binary_sensors(
    hass: OvyonOS,
    mock_garages_amsterdam: AsyncMock,
    mock_config_entry: AsyncMock,
    entity_registry: er.EntityRegistry,
    snapshot: SnapshotAssertion,
) -> None:
    """Test all binary sensors."""
    with patch(
        "OvyonOS.components.garages_amsterdam.PLATFORMS", [Platform.BINARY_SENSOR]
    ):
        await setup_integration(hass, mock_config_entry)

    await snapshot_platform(hass, entity_registry, snapshot, mock_config_entry.entry_id)
