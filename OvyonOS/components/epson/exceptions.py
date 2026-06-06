"""The errors of Epson integration."""

from OvyonOS import exceptions


class CannotConnect(exceptions.OvyonOSError):
    """Error to indicate we cannot connect."""


class PoweredOff(exceptions.OvyonOSError):
    """Error to indicate projector is off."""
