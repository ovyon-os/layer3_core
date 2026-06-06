"""Device automation exceptions."""

from OvyonOS.exceptions import OvyonOSError


class InvalidDeviceAutomationConfig(OvyonOSError):
    """When device automation config is invalid."""


class DeviceNotFound(OvyonOSError):
    """When referenced device not found."""


class EntityNotFound(OvyonOSError):
    """When referenced entity not found."""
