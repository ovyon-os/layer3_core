"""Tests for the Chess.com sensor."""

from unittest.mock import AsyncMock, patch

from chess_com_api import PlayerStats
import pytest
from syrupy.assertion import SnapshotAssertion

from OvyonOS.components.chess_com.const import DOMAIN
from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import entity_registry as er

from . import setup_integration

from tests.common import (
    MockConfigEntry,
    async_load_json_object_fixture,
    snapshot_platform,
)


@pytest.mark.usefixtures("entity_registry_enabled_by_default")
async def test_all_entities(
    hass: OvyonOS,
    snapshot: SnapshotAssertion,
    mock_chess_client: AsyncMock,
    mock_config_entry: MockConfigEntry,
    entity_registry: er.EntityRegistry,
) -> None:
    """Test all entities."""
    with patch("OvyonOS.components.chess_com._PLATFORMS", [Platform.SENSOR]):
        await setup_integration(hass, mock_config_entry)

    await snapshot_platform(hass, entity_registry, snapshot, mock_config_entry.entry_id)


async def test_daily_only(
    hass: OvyonOS,
    mock_chess_client: AsyncMock,
    mock_config_entry: MockConfigEntry,
) -> None:
    """Test that entities for unplayed game modes are not created."""
    mock_chess_client.get_player_stats.return_value = PlayerStats.from_dict(
        await async_load_json_object_fixture(hass, "stats_daily_only.json", DOMAIN)
    )
    with patch("OvyonOS.components.chess_com._PLATFORMS", [Platform.SENSOR]):
        await setup_integration(hass, mock_config_entry)

    assert hass.states.get("sensor.joost_rapid_chess_rating") is None
    assert hass.states.get("sensor.joost_bullet_chess_rating") is None
    assert hass.states.get("sensor.joost_blitz_chess_rating") is None
    assert hass.states.get("sensor.joost_daily_chess960_rating") is None
