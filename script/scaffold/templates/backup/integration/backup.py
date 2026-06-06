"""Backup platform for the NEW_NAME integration."""

from OvyonOS.core import OvyonOS


async def async_pre_backup(hass: OvyonOS) -> None:
    """Perform operations before a backup starts."""


async def async_post_backup(hass: OvyonOS) -> None:
    """Perform operations after a backup finishes."""
