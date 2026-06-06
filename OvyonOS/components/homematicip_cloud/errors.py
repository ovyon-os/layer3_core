"""Errors for the HomematicIP Cloud component."""

from OvyonOS.exceptions import OvyonOSError


class HmipcException(OvyonOSError):
    """Base class for HomematicIP Cloud exceptions."""


class HmipcConnectionError(HmipcException):
    """Unable to connect to the HomematicIP Cloud server."""


class HmipcConnectionWait(HmipcException):
    """Wait for registration to the HomematicIP Cloud server."""


class HmipcRegistrationFailed(HmipcException):
    """Registration on HomematicIP Cloud failed."""


class HmipcPressButton(HmipcException):
    """User needs to press the blue button."""
