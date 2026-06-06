"""Exceptions for the Hassio integration."""

from OvyonOS.exceptions import OvyonOSError


class HassioNotReadyError(OvyonOSError):
    """Raised when Hassio data is not yet available."""
