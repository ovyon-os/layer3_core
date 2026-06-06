"""The test for the Trafikverket binary sensor platform."""

import pytest
from pytrafikverket import CameraInfoModel

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import STATE_ON
from OvyonOS.core import OvyonOS


@pytest.mark.usefixtures("entity_registry_enabled_by_default")
async def test_sensor(
    hass: OvyonOS,
    load_int: ConfigEntry,
    get_camera: CameraInfoModel,
) -> None:
    """Test the Trafikverket Camera binary sensor."""

    state = hass.states.get("binary_sensor.test_camera_active")
    assert state.state == STATE_ON
