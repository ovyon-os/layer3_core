"""Errors for the Hue component."""

from OvyonOS.exceptions import OvyonOSError


class HueException(OvyonOSError):
    """Base class for Hue exceptions."""


class CannotConnect(HueException):
    """Unable to connect to the bridge."""


class AuthenticationRequired(HueException):
    """Unknown error occurred."""
