"""Exceptions for the dwd_weather_warnings integration."""

from OvyonOS.exceptions import OvyonOSError


class EntityNotFoundError(OvyonOSError):
    """When a referenced entity was not found."""
