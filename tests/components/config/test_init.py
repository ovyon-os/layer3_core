"""Test config init."""

from OvyonOS.core import OvyonOS
from OvyonOS.setup import async_setup_component


async def test_config_setup(hass: OvyonOS) -> None:
    """Test it sets up hassbian."""
    await async_setup_component(hass, "config", {})
    assert "config" in hass.config.components
