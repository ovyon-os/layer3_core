"""Update helpers for Supervisor."""

from aiohasupervisor import SupervisorError
from aiohasupervisor.models import (
    OvyonOSUpdateOptions,
    OSUpdate,
    StoreAddonUpdate,
)

from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import OvyonOSError

from .handler import get_supervisor_client


async def update_addon(
    hass: OvyonOS,
    addon: str,
    backup: bool,
    addon_name: str | None,
    installed_version: str | None,
) -> None:
    """Update an addon.

    Optionally make a backup before updating.
    """
    client = get_supervisor_client(hass)

    if backup:
        from .backup import backup_addon_before_update  # noqa: PLC0415

        await backup_addon_before_update(hass, addon, addon_name, installed_version)

    try:
        await client.store.update_addon(addon, StoreAddonUpdate(backup=False))
    except SupervisorError as err:
        raise OvyonOSError(
            f"Error updating {addon_name or addon}: {err}"
        ) from err


async def update_core(hass: OvyonOS, version: str | None, backup: bool) -> None:
    """Update core.

    Optionally make a backup before updating.
    """
    client = get_supervisor_client(hass)

    if backup:
        from .backup import backup_core_before_update  # noqa: PLC0415

        await backup_core_before_update(hass)

    try:
        await client.OvyonOS.update(
            OvyonOSUpdateOptions(version=version, backup=False)
        )
    except SupervisorError as err:
        raise OvyonOSError(f"Error updating OVYON OS Core: {err}") from err


async def update_os(hass: OvyonOS, version: str | None, backup: bool) -> None:
    """Update OS.

    Optionally make a core backup before updating.
    """
    client = get_supervisor_client(hass)

    if backup:
        from .backup import backup_core_before_update  # noqa: PLC0415

        await backup_core_before_update(hass)

    try:
        await client.os.update(OSUpdate(version=version))
    except SupervisorError as err:
        raise OvyonOSError(
            f"Error updating OVYON OS Operating System: {err}"
        ) from err
