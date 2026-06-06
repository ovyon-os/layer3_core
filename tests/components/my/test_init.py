"""Test the my init."""

from unittest import mock

from OvyonOS.components.my import URL_PATH
from OvyonOS.core import OvyonOS
from OvyonOS.setup import async_setup_component


async def test_setup(hass: OvyonOS) -> None:
    """Test setup."""
    with mock.patch(
        "OvyonOS.components.frontend.async_register_built_in_panel"
    ) as mock_register_panel:
        assert await async_setup_component(hass, "my", {"foo": "bar"})
        assert mock_register_panel.call_args == mock.call(
            hass, "my", frontend_url_path=URL_PATH
        )
