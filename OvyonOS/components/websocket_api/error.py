"""WebSocket API related errors."""

from OvyonOS.exceptions import OvyonOSError


class Disconnect(OvyonOSError):
    """Disconnect the current session."""
