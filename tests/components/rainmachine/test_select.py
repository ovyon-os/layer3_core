"""Test RainMachine select entities."""

from typing import Any
from unittest.mock import AsyncMock, patch

from syrupy.assertion import SnapshotAssertion

from OvyonOS.components.rainmachine import DOMAIN
from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import entity_registry as er
from OvyonOS.setup import async_setup_component

from tests.common import MockConfigEntry, snapshot_platform


async def test_select_entities(
    hass: OvyonOS,
    entity_registry: er.EntityRegistry,
    snapshot: SnapshotAssertion,
    config: dict[str, Any],
    config_entry: MockConfigEntry,
    client: AsyncMock,
) -> None:
    """Test select entities."""
    with (
        patch("OvyonOS.components.rainmachine.Client", return_value=client),
        patch("OvyonOS.components.rainmachine.PLATFORMS", [Platform.SELECT]),
    ):
        assert await async_setup_component(hass, DOMAIN, config)
        await hass.async_block_till_done()
    await snapshot_platform(hass, entity_registry, snapshot, config_entry.entry_id)
