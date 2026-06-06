"""Exceptions for fitbit API calls.

These exceptions provide common exceptions for the async
and sync client libraries.
"""

from OvyonOS.exceptions import OvyonOSError


class FitbitApiException(OvyonOSError):
    """Error talking to the fitbit API."""


class FitbitAuthException(FitbitApiException):
    """Authentication related error talking to the fitbit API."""
