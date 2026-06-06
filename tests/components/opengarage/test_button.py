"""Test the OpenGarage Browser buttons."""

from unittest.mock import MagicMock

from OvyonOS.components import button
from OvyonOS.const import ATTR_ENTITY_ID
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import device_registry as dr, entity_registry as er

from tests.common import MockConfigEntry


async def test_buttons(
    hass: OvyonOS,
    mock_opengarage: MagicMock,
    init_integration: MockConfigEntry,
    entity_registry: er.EntityRegistry,
    device_registry: dr.DeviceRegistry,
) -> None:
    """Test standard OpenGarage buttons."""
    entry = entity_registry.async_get("button.garage_abcdef_restart")
    assert entry
    assert entry.unique_id == "12345_restart"
    await hass.services.async_call(
        button.DOMAIN,
        button.SERVICE_PRESS,
        {ATTR_ENTITY_ID: "button.garage_abcdef_restart"},
        blocking=True,
    )
    assert len(mock_opengarage.reboot.mock_calls) == 1

    assert entry.device_id
    device_entry = device_registry.async_get(entry.device_id)
    assert device_entry
