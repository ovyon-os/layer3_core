"""The test for the sensibo sensor."""

from unittest.mock import Mock

from yalesmartalarmclient import YaleSmartAlarmData

from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


async def test_coordinator_setup_and_update_errors(
    hass: OvyonOS,
    load_config_entry: tuple[MockConfigEntry, Mock],
    get_data: YaleSmartAlarmData,
) -> None:
    """Test the Yale Smart Living coordinator with errors."""

    state = hass.states.get("sensor.smoke_alarm_temperature")
    assert state.state == "21"
