"""Test Filter component setup process."""

from OvyonOS.components.recorder import Recorder
from OvyonOS.config_entries import ConfigEntryState
from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


async def test_unload_entry(
    recorder_mock: Recorder, hass: OvyonOS, loaded_entry: MockConfigEntry
) -> None:
    """Test unload an entry."""

    assert loaded_entry.state is ConfigEntryState.LOADED
    assert await hass.config_entries.async_unload(loaded_entry.entry_id)
    await hass.async_block_till_done()
    assert loaded_entry.state is ConfigEntryState.NOT_LOADED
