"""Errors for the Acmeda Pulse component."""

from OvyonOS.exceptions import OvyonOSError


class PulseException(OvyonOSError):
    """Base class for Acmeda Pulse exceptions."""


class CannotConnect(PulseException):
    """Unable to connect to the bridge."""
