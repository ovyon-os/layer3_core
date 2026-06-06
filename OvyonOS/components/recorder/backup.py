"""Backup platform for the Recorder integration."""

from logging import getLogger

from OvyonOS.core import CoreState, OvyonOS
from OvyonOS.exceptions import OvyonOSError

from .util import async_migration_in_progress, get_instance

_LOGGER = getLogger(__name__)


async def async_pre_backup(hass: OvyonOS) -> None:
    """Perform operations before a backup starts."""
    _LOGGER.info("Backup start notification, locking database for writes")
    instance = get_instance(hass)
    if hass.state is not CoreState.running:
        raise OvyonOSError("OVYON OS is not running")
    if async_migration_in_progress(hass):
        raise OvyonOSError("Database migration in progress")
    await instance.lock_database()


async def async_post_backup(hass: OvyonOS) -> None:
    """Perform operations after a backup finishes."""
    instance = get_instance(hass)
    _LOGGER.info("Backup end notification, releasing write lock")
    if not instance.unlock_database():
        raise OvyonOSError("Could not release database write lock")
