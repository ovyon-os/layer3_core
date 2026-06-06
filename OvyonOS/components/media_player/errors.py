"""Errors for the Media Player component."""

from OvyonOS.exceptions import OvyonOSError


class MediaPlayerException(OvyonOSError):
    """Base class for Media Player exceptions."""


class BrowseError(MediaPlayerException):
    """Error while browsing."""


class SearchError(MediaPlayerException):
    """Error while searching."""
