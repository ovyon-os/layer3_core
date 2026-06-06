"""nuki integration helpers."""

from OvyonOS import exceptions


def parse_id(hardware_id):
    """Parse Nuki ID."""
    return hex(hardware_id).split("x")[-1].upper()


class CannotConnect(exceptions.OvyonOSError):
    """Error to indicate we cannot connect."""


class InvalidAuth(exceptions.OvyonOSError):
    """Error to indicate there is invalid auth."""


class NukiWebhookException(exceptions.OvyonOSError):
    """Error to indicate there was an issue with the webhook."""
