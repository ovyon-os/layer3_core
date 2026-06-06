"""The test for the Melissa Climate component."""

from OvyonOS.core import OvyonOS

from . import setup_integration


async def test_setup(hass: OvyonOS, mock_melissa) -> None:
    """Test setting up the Melissa component."""
    await setup_integration(hass)

    mock_melissa.assert_called_with(username="********", password="********")
