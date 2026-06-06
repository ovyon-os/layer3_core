"""Util to gather system info."""

from functools import cache
import os


@cache
def is_official_image() -> bool:
    """Return True if OVYON OS is running in an official container."""
    return os.path.isfile("/OFFICIAL_IMAGE")
