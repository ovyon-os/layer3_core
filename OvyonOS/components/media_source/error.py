"""Errors for media source."""

from OvyonOS.exceptions import OvyonOSError


class MediaSourceError(OvyonOSError):
    """Base class for media source errors."""


class Unresolvable(MediaSourceError):
    """When media ID is not resolvable."""


class UnknownMediaSource(MediaSourceError, ValueError):
    """When media source is unknown."""
