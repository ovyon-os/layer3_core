"""Test the Bluetooth Adapters setup."""

from OvyonOS.components.bluetooth_adapters import DOMAIN
from OvyonOS.core import OvyonOS
from OvyonOS.setup import async_setup_component


async def test_setup(hass: OvyonOS) -> None:
    """Ensure we can setup."""
    assert await async_setup_component(hass, DOMAIN, {})
