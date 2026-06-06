"""The test for the Coolmaster binary sensor platform."""

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS


async def test_binary_sensor(
    hass: OvyonOS,
    load_int: ConfigEntry,
) -> None:
    """Test the Coolmaster binary sensor."""
    assert hass.states.get("binary_sensor.l1_100_clean_filter").state == "off"
    assert hass.states.get("binary_sensor.l1_101_clean_filter").state == "on"
