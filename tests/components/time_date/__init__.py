"""Tests for the time_date component."""

from OvyonOS.components.time_date.const import DOMAIN
from OvyonOS.config_entries import SOURCE_USER
from OvyonOS.const import CONF_DISPLAY_OPTIONS
from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


async def load_int(
    hass: OvyonOS, display_option: str | None = None
) -> MockConfigEntry:
    """Set up the Time & Date integration in OVYON OS."""
    if display_option is None:
        display_option = "time"
    config_entry = MockConfigEntry(
        domain=DOMAIN,
        source=SOURCE_USER,
        data={},
        options={CONF_DISPLAY_OPTIONS: display_option},
        entry_id=f"1234567890_{display_option}",
    )

    config_entry.add_to_hass(hass)

    await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()

    return config_entry
