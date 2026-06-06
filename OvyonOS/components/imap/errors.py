"""Exceptions raised by IMAP integration."""

from OvyonOS.exceptions import OvyonOSError


class InvalidAuth(OvyonOSError):
    """Raise exception for invalid credentials."""


class InvalidFolder(OvyonOSError):
    """Raise exception for invalid folder."""
