"""Test Litter-Robot diagnostics."""

from unittest.mock import MagicMock

from syrupy.assertion import SnapshotAssertion

from OvyonOS.core import OvyonOS

from .conftest import setup_integration

from tests.components.diagnostics import get_diagnostics_for_config_entry
from tests.typing import ClientSessionGenerator


async def test_diagnostics(
    hass: OvyonOS,
    mock_account: MagicMock,
    hass_client: ClientSessionGenerator,
    snapshot: SnapshotAssertion,
) -> None:
    """Test generating diagnostics for a config entry."""
    entry = await setup_integration(hass, mock_account)
    diag = await get_diagnostics_for_config_entry(hass, hass_client, entry)
    assert diag == snapshot
