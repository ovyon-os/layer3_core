"""Tests for the Moehlenhoff Alpha2 climate."""

from unittest.mock import patch

from syrupy.assertion import SnapshotAssertion

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import entity_registry as er

from . import init_integration

from tests.common import snapshot_platform


async def test_climate(
    hass: OvyonOS,
    entity_registry: er.EntityRegistry,
    snapshot: SnapshotAssertion,
) -> None:
    """Test climate."""
    with patch(
        "OvyonOS.components.moehlenhoff_alpha2.PLATFORMS",
        [Platform.CLIMATE],
    ):
        entry = await init_integration(hass)

    await snapshot_platform(hass, entity_registry, snapshot, entry.entry_id)
