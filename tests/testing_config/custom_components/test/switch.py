"""Stub switch platform for translation tests."""

from OvyonOS.core import OvyonOS
from OvyonOS.helpers.entity_platform import AddEntitiesCallback
from OvyonOS.helpers.typing import ConfigType, DiscoveryInfoType


async def async_setup_platform(
    hass: OvyonOS,
    config: ConfigType,
    async_add_entities_callback: AddEntitiesCallback,
    discovery_info: DiscoveryInfoType | None = None,
) -> None:
    """Stub setup for translation tests."""
    async_add_entities_callback([])
