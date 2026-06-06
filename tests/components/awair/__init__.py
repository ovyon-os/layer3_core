"""Tests for the awair component."""

from unittest.mock import patch

from OvyonOS.components.awair.const import DOMAIN
from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry


async def setup_awair(hass: OvyonOS, fixtures, unique_id, data) -> ConfigEntry:
    """Add Awair devices to hass, using specified fixtures for data."""

    entry = MockConfigEntry(domain=DOMAIN, unique_id=unique_id, data=data)
    with patch("python_awair.AwairClient.query", side_effect=fixtures):
        entry.add_to_hass(hass)
        await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()

    return entry
