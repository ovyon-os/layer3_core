"""Errors for assist satellite."""

from OvyonOS.exceptions import OvyonOSError


class AssistSatelliteError(OvyonOSError):
    """Base class for assist satellite errors."""


class SatelliteBusyError(AssistSatelliteError):
    """Satellite is busy and cannot handle the request."""
