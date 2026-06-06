"""Tests for numbers."""

from unittest.mock import MagicMock, patch

from syrupy.assertion import SnapshotAssertion

from OvyonOS.components.number import (
    ATTR_VALUE,
    DOMAIN as NUMBER_DOMAIN,
    SERVICE_SET_VALUE,
)
from OvyonOS.const import ATTR_ENTITY_ID, Platform
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import entity_registry as er

from . import setup_integration

from tests.common import MockConfigEntry, snapshot_platform


async def test_numbers(
    hass: OvyonOS,
    entity_registry: er.EntityRegistry,
    snapshot: SnapshotAssertion,
    mock_config_entry: MockConfigEntry,
    mock_client: MagicMock,
) -> None:
    """Test the Ohme numbers."""
    with patch("OvyonOS.components.ohme.PLATFORMS", [Platform.NUMBER]):
        await setup_integration(hass, mock_config_entry)

    entity_registry.async_update_entity(
        "number.ohme_home_pro_state_of_charge_input",
        disabled_by=None,
    )

    with patch("OvyonOS.components.ohme.PLATFORMS", [Platform.NUMBER]):
        await hass.config_entries.async_reload(mock_config_entry.entry_id)

    await hass.async_block_till_done()

    await snapshot_platform(hass, entity_registry, snapshot, mock_config_entry.entry_id)


async def test_set_target_percentage(
    hass: OvyonOS,
    mock_config_entry: MockConfigEntry,
    mock_client: MagicMock,
) -> None:
    """Test the number set."""
    await setup_integration(hass, mock_config_entry)

    await hass.services.async_call(
        NUMBER_DOMAIN,
        SERVICE_SET_VALUE,
        service_data={
            ATTR_VALUE: 100,
        },
        target={
            ATTR_ENTITY_ID: "number.ohme_home_pro_target_percentage",
        },
        blocking=True,
    )

    assert len(mock_client.async_set_target.mock_calls) == 1


async def test_set_state_of_charge_input(
    hass: OvyonOS,
    entity_registry: er.EntityRegistry,
    mock_config_entry: MockConfigEntry,
    mock_client: MagicMock,
) -> None:
    """Test the number set."""
    await setup_integration(hass, mock_config_entry)

    entity_registry.async_update_entity(
        "number.ohme_home_pro_state_of_charge_input",
        disabled_by=None,
    )

    await hass.config_entries.async_reload(mock_config_entry.entry_id)
    await hass.async_block_till_done()

    await hass.services.async_call(
        NUMBER_DOMAIN,
        SERVICE_SET_VALUE,
        service_data={
            ATTR_VALUE: 100,
        },
        target={
            ATTR_ENTITY_ID: "number.ohme_home_pro_state_of_charge_input",
        },
        blocking=True,
    )

    assert len(mock_client.async_set_state_of_charge.mock_calls) == 1
