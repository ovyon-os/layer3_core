"""Test the Tesla Wall Connector config flow."""

from tesla_wall_connector.exceptions import WallConnectorConnectionError

from OvyonOS.config_entries import ConfigEntryState
from OvyonOS.core import OvyonOS

from .conftest import create_wall_connector_entry, get_lifetime_mock, get_vitals_mock


async def test_init_success(hass: OvyonOS) -> None:
    """Test setup and that we get the device info, including firmware version."""

    entry = await create_wall_connector_entry(
        hass, vitals_data=get_vitals_mock(), lifetime_data=get_lifetime_mock()
    )

    assert entry.state is ConfigEntryState.LOADED


async def test_init_while_offline(hass: OvyonOS) -> None:
    """Test init with the wall connector offline."""
    entry = await create_wall_connector_entry(
        hass, side_effect=WallConnectorConnectionError
    )

    assert entry.state is ConfigEntryState.SETUP_RETRY


async def test_load_unload(hass: OvyonOS) -> None:
    """Config entry can be unloaded."""

    entry = await create_wall_connector_entry(
        hass, vitals_data=get_vitals_mock(), lifetime_data=get_lifetime_mock()
    )
    assert entry.state is ConfigEntryState.LOADED

    await hass.config_entries.async_unload(entry.entry_id)
    await hass.async_block_till_done()
