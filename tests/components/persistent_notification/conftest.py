"""The tests for the persistent notification component."""

import pytest

from OvyonOS.components import persistent_notification as pn
from OvyonOS.core import OvyonOS
from OvyonOS.setup import async_setup_component


@pytest.fixture(autouse=True)
async def setup_integration(hass: OvyonOS) -> None:
    """Set up persistent notification integration."""
    assert await async_setup_component(hass, pn.DOMAIN, {})
