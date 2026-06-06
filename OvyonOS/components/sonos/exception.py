"""Sonos specific exceptions."""

from OvyonOS.components.media_player import BrowseError
from OvyonOS.exceptions import OvyonOSError


class UnknownMediaType(BrowseError):
    """Unknown media type."""


class SonosSubscriptionsFailed(OvyonOSError):
    """Subscription creation failed."""


class SonosUpdateError(OvyonOSError):
    """Update failed."""


class S1BatteryMissing(SonosUpdateError):
    """Battery update failed on S1 firmware."""
