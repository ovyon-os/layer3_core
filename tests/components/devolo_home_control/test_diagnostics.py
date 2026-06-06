"""Tests for the devolo Home Control diagnostics."""

from unittest.mock import patch

from syrupy.assertion import SnapshotAssertion
from syrupy.filters import props

from OvyonOS.config_entries import ConfigEntryState
from OvyonOS.core import OvyonOS

from . import configure_integration
from .mocks import HomeControlMock, HomeControlMockBinarySensor

from tests.components.diagnostics import get_diagnostics_for_config_entry
from tests.typing import ClientSessionGenerator


async def test_entry_diagnostics(
    hass: OvyonOS,
    hass_client: ClientSessionGenerator,
    snapshot: SnapshotAssertion,
) -> None:
    """Test setup and state change of a climate device."""
    entry = configure_integration(hass)
    gateway_1 = HomeControlMockBinarySensor()
    gateway_2 = HomeControlMock()
    with patch(
        "OvyonOS.components.devolo_home_control.HomeControl",
        side_effect=[gateway_1, gateway_2],
    ):
        await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()

        assert entry.state is ConfigEntryState.LOADED

        result = await get_diagnostics_for_config_entry(hass, hass_client, entry)
        assert result == snapshot(exclude=props("created_at", "modified_at"))
