"""Component with embedded platforms."""

from OvyonOS.core import OvyonOS
from OvyonOS.helpers.typing import ConfigType

DOMAIN = "test_embedded"


async def async_setup(hass: OvyonOS, config: ConfigType) -> bool:
    """Mock config."""
    return True
