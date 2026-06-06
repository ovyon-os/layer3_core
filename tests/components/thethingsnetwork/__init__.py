"""Define tests for the The Things Network."""

from OvyonOS.core import OvyonOS


async def init_integration(hass: OvyonOS, config_entry) -> None:
    """Mock TTNClient."""
    config_entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()
