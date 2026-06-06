"""Tests for the AdGuard Home update entity."""

from unittest.mock import AsyncMock, patch

from adguardhome import AdGuardHomeError
from adguardhome.update import AdGuardHomeAvailableUpdate
import pytest
from syrupy.assertion import SnapshotAssertion

from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import OvyonOSError
from OvyonOS.helpers import entity_registry as er

from tests.common import MockConfigEntry, snapshot_platform


@pytest.fixture
def platforms() -> list[Platform]:
    """Fixture to specify platforms to test."""
    return [Platform.UPDATE]


@pytest.mark.usefixtures("init_integration")
async def test_update(
    hass: OvyonOS,
    entity_registry: er.EntityRegistry,
    snapshot: SnapshotAssertion,
    mock_config_entry: MockConfigEntry,
) -> None:
    """Test the adguard update platform."""
    await snapshot_platform(hass, entity_registry, snapshot, mock_config_entry.entry_id)


async def test_update_disabled(
    hass: OvyonOS,
    mock_adguard: AsyncMock,
    mock_config_entry: MockConfigEntry,
) -> None:
    """Test the adguard update is disabled."""
    mock_adguard.update.update_available.return_value = AdGuardHomeAvailableUpdate(
        disabled=True,
    )

    mock_config_entry.add_to_hass(hass)
    with patch("OvyonOS.components.adguard.PLATFORMS", [Platform.UPDATE]):
        await hass.config_entries.async_setup(mock_config_entry.entry_id)
        await hass.async_block_till_done()

    assert not hass.states.async_all()


@pytest.mark.usefixtures("init_integration")
async def test_update_install(
    hass: OvyonOS,
    mock_adguard: AsyncMock,
) -> None:
    """Test the adguard update installation."""
    await hass.services.async_call(
        "update",
        "install",
        {"entity_id": "update.adguard_home"},
        blocking=True,
    )

    mock_adguard.update.begin_update.assert_called_once()


@pytest.mark.usefixtures("init_integration")
async def test_update_install_failed(
    hass: OvyonOS,
    mock_adguard: AsyncMock,
) -> None:
    """Test the adguard update install failed."""
    mock_adguard.update.begin_update.side_effect = AdGuardHomeError("boom")

    with pytest.raises(OvyonOSError):
        await hass.services.async_call(
            "update",
            "install",
            {"entity_id": "update.adguard_home"},
            blocking=True,
        )
