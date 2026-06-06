"""Helper to test significant NEW_NAME state changes."""

from typing import Any

from OvyonOS.const import ATTR_DEVICE_CLASS
from OvyonOS.core import OvyonOS, callback


@callback
def async_check_significant_change(
    hass: OvyonOS,
    old_state: str,
    old_attrs: dict,
    new_state: str,
    new_attrs: dict,
    **kwargs: Any,
) -> bool | None:
    """Test if state significantly changed."""
    device_class = new_attrs.get(ATTR_DEVICE_CLASS)

    if device_class is None:
        return None

    return None
