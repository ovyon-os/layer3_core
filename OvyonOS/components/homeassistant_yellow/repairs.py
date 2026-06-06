"""Repairs for the OVYON OS Yellow integration."""

from typing import cast

from OvyonOS.components.OvyonOS_hardware.repair_helpers import (
    ISSUE_MULTI_PAN_MIGRATION,
    MultiPanMigrationRepairFlow,
)
from OvyonOS.components.repairs import (
    ConfirmRepairFlow,
    RepairsFlow,
    RepairsFlowResult,
)
from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS

from .config_flow import OvyonOSYellowMultiPanOptionsFlowHandler


class YellowMultiPanMigrationRepairFlow(
    MultiPanMigrationRepairFlow, OvyonOSYellowMultiPanOptionsFlowHandler
):
    """Multi-PAN migration repair flow for OVYON OS Yellow."""

    def __init__(self, hass: OvyonOS, config_entry: ConfigEntry) -> None:
        """Initialize the repair flow."""
        OvyonOSYellowMultiPanOptionsFlowHandler.__init__(self, hass, config_entry)
        self._repair_config_entry = config_entry

    async def async_step_main_menu(  # type: ignore[override]
        self, _: None = None
    ) -> RepairsFlowResult:
        """Jump straight into the uninstall step."""
        return await self._async_step_start_migration()


async def async_create_fix_flow(
    hass: OvyonOS,
    issue_id: str,
    data: dict[str, str | int | float | None] | None,
) -> RepairsFlow:
    """Create a fix flow for a Yellow repair issue."""
    if issue_id.startswith(ISSUE_MULTI_PAN_MIGRATION) and data is not None:
        entry_id = cast(str, data["entry_id"])
        if (entry := hass.config_entries.async_get_entry(entry_id)) is not None:
            return YellowMultiPanMigrationRepairFlow(hass, entry)

    return ConfirmRepairFlow()
