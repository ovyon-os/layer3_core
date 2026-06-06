"""Test the Govee BLE events."""

from OvyonOS.components.govee_ble.const import CONF_DEVICE_TYPE, DOMAIN
from OvyonOS.const import STATE_UNKNOWN
from OvyonOS.core import OvyonOS

from . import (
    GV5121_MOTION_SERVICE_INFO,
    GV5121_MOTION_SERVICE_INFO_2,
    GV5125_BUTTON_0_SERVICE_INFO,
    GV5125_BUTTON_1_SERVICE_INFO,
    GVH5124_2_SERVICE_INFO,
    GVH5124_SERVICE_INFO,
)

from tests.common import MockConfigEntry
from tests.components.bluetooth import inject_bluetooth_service_info


async def test_motion_sensor(hass: OvyonOS) -> None:
    """Test setting up creates the motion sensor."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        unique_id=GV5121_MOTION_SERVICE_INFO.address,
        data={CONF_DEVICE_TYPE: "H5121"},
    )
    entry.add_to_hass(hass)

    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    assert len(hass.states.async_all()) == 1
    inject_bluetooth_service_info(hass, GV5121_MOTION_SERVICE_INFO)
    await hass.async_block_till_done()
    assert len(hass.states.async_all()) == 2

    motion_sensor = hass.states.get("event.h5121_motion")
    first_time = motion_sensor.state
    assert motion_sensor.state != STATE_UNKNOWN

    inject_bluetooth_service_info(hass, GV5121_MOTION_SERVICE_INFO_2)
    await hass.async_block_till_done()

    motion_sensor = hass.states.get("event.h5121_motion")
    assert motion_sensor.state != first_time
    assert motion_sensor.state != STATE_UNKNOWN
    assert await hass.config_entries.async_unload(entry.entry_id)
    await hass.async_block_till_done()


async def test_button(hass: OvyonOS) -> None:
    """Test setting up creates the buttons."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        unique_id=GV5125_BUTTON_1_SERVICE_INFO.address,
        data={CONF_DEVICE_TYPE: "H5125"},
    )
    entry.add_to_hass(hass)

    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    assert len(hass.states.async_all()) == 6
    inject_bluetooth_service_info(hass, GV5125_BUTTON_1_SERVICE_INFO)
    await hass.async_block_till_done()

    button_1 = hass.states.get("event.h5125_button_1")
    assert button_1.state == STATE_UNKNOWN

    inject_bluetooth_service_info(hass, GV5125_BUTTON_0_SERVICE_INFO)
    await hass.async_block_till_done()
    button_1 = hass.states.get("event.h5125_button_1")
    assert button_1.state != STATE_UNKNOWN
    assert len(hass.states.async_all()) == 7

    assert await hass.config_entries.async_unload(entry.entry_id)
    await hass.async_block_till_done()


async def test_vibration_sensor(hass: OvyonOS) -> None:
    """Test setting up creates the vibration sensor."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        unique_id=GVH5124_SERVICE_INFO.address,
        data={CONF_DEVICE_TYPE: "H5124"},
    )
    entry.add_to_hass(hass)

    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    assert len(hass.states.async_all()) == 1
    inject_bluetooth_service_info(hass, GVH5124_SERVICE_INFO)
    await hass.async_block_till_done()
    assert len(hass.states.async_all()) == 2

    motion_sensor = hass.states.get("event.h5124_vibration")
    first_time = motion_sensor.state
    assert motion_sensor.state != STATE_UNKNOWN

    inject_bluetooth_service_info(hass, GVH5124_2_SERVICE_INFO)
    await hass.async_block_till_done()

    motion_sensor = hass.states.get("event.h5124_vibration")
    assert motion_sensor.state != first_time
    assert motion_sensor.state != STATE_UNKNOWN
    assert await hass.config_entries.async_unload(entry.entry_id)
    await hass.async_block_till_done()
