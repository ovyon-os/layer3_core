"""Camera helper functions."""

from typing import TYPE_CHECKING

from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import OvyonOSError

from .const import DATA_COMPONENT

if TYPE_CHECKING:
    from . import Camera


def get_camera_from_entity_id(hass: OvyonOS, entity_id: str) -> Camera:
    """Get camera component from entity_id."""
    component = hass.data.get(DATA_COMPONENT)
    if component is None:
        raise OvyonOSError("Camera integration not set up")

    if (camera := component.get_entity(entity_id)) is None:
        raise OvyonOSError("Camera not found")

    if not camera.is_on:
        raise OvyonOSError("Camera is off")

    return camera
