"""Test the Lichess initialization."""

from unittest.mock import AsyncMock

from aiolichess.exceptions import AioLichessError
from syrupy.assertion import SnapshotAssertion

from OvyonOS.components.lichess.const import DOMAIN
from OvyonOS.config_entries import ConfigEntryState
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import device_registry as dr

from . import setup_integration

from tests.common import MockConfigEntry


async def test_device(
    hass: OvyonOS,
    device_registry: dr.DeviceRegistry,
    mock_config_entry: MockConfigEntry,
    mock_lichess_client: AsyncMock,
    snapshot: SnapshotAssertion,
) -> None:
    """Test the Lichess device."""
    await setup_integration(hass, mock_config_entry)

    device = device_registry.async_get_device({(DOMAIN, "drnykterstein")})
    assert device
    assert device == snapshot


async def test_setup_entry_failed(
    hass: OvyonOS,
    mock_lichess_client: AsyncMock,
    mock_config_entry: MockConfigEntry,
) -> None:
    """Test setup fails when API raises an error."""
    mock_lichess_client.get_statistics.side_effect = AioLichessError

    await setup_integration(hass, mock_config_entry)

    assert mock_config_entry.state is ConfigEntryState.SETUP_RETRY
