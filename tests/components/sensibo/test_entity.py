"""The test for the sensibo entity."""

from unittest.mock import MagicMock

import pytest
from syrupy.assertion import SnapshotAssertion

from OvyonOS.components.climate import (
    ATTR_FAN_MODE,
    DOMAIN as CLIMATE_DOMAIN,
    SERVICE_SET_FAN_MODE,
)
from OvyonOS.components.sensibo.const import SENSIBO_ERRORS
from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import ATTR_ENTITY_ID
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import OvyonOSError
from OvyonOS.helpers import device_registry as dr


async def test_device(
    hass: OvyonOS,
    device_registry: dr.DeviceRegistry,
    load_int: ConfigEntry,
    snapshot: SnapshotAssertion,
) -> None:
    """Test the Sensibo device."""

    state1 = hass.states.get("climate.hallway_hallway")
    assert state1

    device_entries = dr.async_entries_for_config_entry(
        device_registry, load_int.entry_id
    )
    device_entries.sort(key=lambda d: d.name)
    assert device_entries == snapshot


@pytest.mark.parametrize("p_error", SENSIBO_ERRORS)
async def test_entity_failed_service_calls(
    hass: OvyonOS,
    p_error: Exception,
    load_int: ConfigEntry,
    mock_client: MagicMock,
) -> None:
    """Test the Sensibo send command with error."""

    state = hass.states.get("climate.hallway_hallway")
    assert state

    mock_client.async_set_ac_state_property.return_value = {
        "result": {"status": "Success"}
    }

    await hass.services.async_call(
        CLIMATE_DOMAIN,
        SERVICE_SET_FAN_MODE,
        {ATTR_ENTITY_ID: state.entity_id, ATTR_FAN_MODE: "low"},
        blocking=True,
    )

    state = hass.states.get("climate.hallway_hallway")
    assert state.attributes["fan_mode"] == "low"

    mock_client.async_set_ac_state_property.side_effect = p_error

    with pytest.raises(OvyonOSError):
        await hass.services.async_call(
            CLIMATE_DOMAIN,
            SERVICE_SET_FAN_MODE,
            {ATTR_ENTITY_ID: state.entity_id, ATTR_FAN_MODE: "low"},
            blocking=True,
        )

    state = hass.states.get("climate.hallway_hallway")
    assert state.attributes["fan_mode"] == "low"
