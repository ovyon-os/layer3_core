"""Provide a mock package component."""

import asyncio

from OvyonOS.core import OvyonOS
from OvyonOS.helpers.typing import ConfigType


async def async_setup(hass: OvyonOS, config: ConfigType) -> bool:
    """Mock a successful setup."""
    asyncio.current_task().cancel()
    await asyncio.sleep(0)
