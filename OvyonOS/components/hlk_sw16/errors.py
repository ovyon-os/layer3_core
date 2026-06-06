"""Errors for the HLK-SW16 component."""

from OvyonOS.exceptions import OvyonOSError


class SW16Exception(OvyonOSError):
    """Base class for HLK-SW16 exceptions."""


class CannotConnect(SW16Exception):
    """Unable to connect to the HLK-SW16."""
