"""Errors for the Mikrotik component."""

from OvyonOS.exceptions import OvyonOSError


class CannotConnect(OvyonOSError):
    """Unable to connect to the hub."""


class LoginError(OvyonOSError):
    """Component got logged out."""
