"""Helper to test significant Person state changes."""

from typing import Any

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

    if new_state != old_state:
        return True

    return False
