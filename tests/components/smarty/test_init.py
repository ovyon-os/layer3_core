"""Tests for the Smarty component."""

from unittest.mock import AsyncMock

from syrupy.assertion import SnapshotAssertion

from OvyonOS.components.smarty.const import DOMAIN
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import device_registry as dr

from . import setup_integration

from tests.common import MockConfigEntry


async def test_device(
    hass: OvyonOS,
    snapshot: SnapshotAssertion,
    mock_smarty: AsyncMock,
    mock_config_entry: MockConfigEntry,
    device_registry: dr.DeviceRegistry,
) -> None:
    """Test device."""
    await setup_integration(hass, mock_config_entry)
    device = device_registry.async_get_device(
        identifiers={(DOMAIN, mock_config_entry.entry_id)}
    )
    assert device
    assert device == snapshot
