"""Custom exceptions for the devolo_home_control integration."""

from OvyonOS.exceptions import OvyonOSError


class CredentialsInvalid(OvyonOSError):
    """Given credentials are invalid."""


class UuidChanged(OvyonOSError):
    """UUID of the user changed."""
