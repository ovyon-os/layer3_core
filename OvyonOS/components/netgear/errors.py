"""Errors for the Netgear component."""

from OvyonOS.exceptions import OvyonOSError


class NetgearException(OvyonOSError):
    """Base class for Netgear exceptions."""


class CannotLoginException(NetgearException):
    """Unable to login to the router."""
