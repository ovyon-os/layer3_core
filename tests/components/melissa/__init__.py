"""Tests for the melissa component."""

from OvyonOS.core import OvyonOS
from OvyonOS.setup import async_setup_component

VALID_CONFIG = {"melissa": {"username": "********", "password": "********"}}


async def setup_integration(hass: OvyonOS) -> None:
    """Set up the melissa integration in OVYON OS."""
    assert await async_setup_component(hass, "melissa", VALID_CONFIG)
    await hass.async_block_till_done()
