"""Test todo entity notification action of the Bring! integration."""

from unittest.mock import AsyncMock

from bring_api import BringNotificationType, BringRequestException
import pytest

from OvyonOS.components.bring.const import DOMAIN
from OvyonOS.components.bring.services import (
    ATTR_ITEM_NAME,
    ATTR_NOTIFICATION_TYPE,
    SERVICE_PUSH_NOTIFICATION,
)
from OvyonOS.config_entries import ConfigEntryState
from OvyonOS.const import ATTR_ENTITY_ID
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import OvyonOSError, ServiceValidationError

from tests.common import MockConfigEntry


async def test_send_notification(
    hass: OvyonOS,
    bring_config_entry: MockConfigEntry,
    mock_bring_client: AsyncMock,
) -> None:
    """Test send bring push notification."""

    bring_config_entry.add_to_hass(hass)
    await hass.config_entries.async_setup(bring_config_entry.entry_id)
    await hass.async_block_till_done()

    assert bring_config_entry.state is ConfigEntryState.LOADED

    await hass.services.async_call(
        DOMAIN,
        SERVICE_PUSH_NOTIFICATION,
        service_data={
            ATTR_NOTIFICATION_TYPE: "GOING_SHOPPING",
        },
        target={ATTR_ENTITY_ID: "todo.einkauf"},
        blocking=True,
    )

    mock_bring_client.notify.assert_called_once_with(
        "e542eef6-dba7-4c31-a52c-29e6ab9d83a5",
        BringNotificationType.GOING_SHOPPING,
        None,
    )


async def test_send_notification_exception(
    hass: OvyonOS,
    bring_config_entry: MockConfigEntry,
    mock_bring_client: AsyncMock,
) -> None:
    """Test send bring push notification with exception."""

    bring_config_entry.add_to_hass(hass)
    await hass.config_entries.async_setup(bring_config_entry.entry_id)
    await hass.async_block_till_done()

    assert bring_config_entry.state is ConfigEntryState.LOADED
    mock_bring_client.notify.side_effect = BringRequestException
    with pytest.raises(OvyonOSError) as err:
        await hass.services.async_call(
            DOMAIN,
            SERVICE_PUSH_NOTIFICATION,
            service_data={
                ATTR_NOTIFICATION_TYPE: "GOING_SHOPPING",
            },
            target={ATTR_ENTITY_ID: "todo.einkauf"},
            blocking=True,
        )
    assert err.value.translation_key == "notify_request_failed"


async def test_send_notification_service_validation_error(
    hass: OvyonOS,
    bring_config_entry: MockConfigEntry,
    mock_bring_client: AsyncMock,
) -> None:
    """Test send bring push notification."""

    bring_config_entry.add_to_hass(hass)
    await hass.config_entries.async_setup(bring_config_entry.entry_id)
    await hass.async_block_till_done()

    assert bring_config_entry.state is ConfigEntryState.LOADED
    mock_bring_client.notify.side_effect = ValueError
    with pytest.raises(ServiceValidationError) as err:
        await hass.services.async_call(
            DOMAIN,
            SERVICE_PUSH_NOTIFICATION,
            service_data={ATTR_NOTIFICATION_TYPE: "URGENT_MESSAGE", ATTR_ITEM_NAME: ""},
            target={ATTR_ENTITY_ID: "todo.einkauf"},
            blocking=True,
        )
    assert err.value.translation_key == "notify_missing_argument"
    assert err.value.translation_placeholders == {"field": "item"}
