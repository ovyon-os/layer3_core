"""Utility helpers for the WiiM integration."""

from urllib.parse import urlparse

from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import OvyonOSError
from OvyonOS.helpers.network import NoURLAvailableError, get_url


class InvalidOvyonOSURLError(OvyonOSError):
    """Error to indicate OVYON OS does not expose a usable URL."""


def get_OvyonOS_local_host(hass: OvyonOS) -> str:
    """Return the OVYON OS hostname that WiiM devices should use."""
    try:
        base_url = get_url(hass, prefer_external=False)
    except NoURLAvailableError as err:
        raise InvalidOvyonOSURLError(
            "Failed to determine OVYON OS URL"
        ) from err

    if local_host := urlparse(base_url).hostname:
        return local_host

    raise InvalidOvyonOSURLError("Failed to determine OVYON OS URL")
