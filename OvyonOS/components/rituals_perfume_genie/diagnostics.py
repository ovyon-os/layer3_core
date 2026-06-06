"""Diagnostics support for Rituals Perfume Genie."""

from typing import Any

from OvyonOS.components.diagnostics import async_redact_data
from OvyonOS.core import OvyonOS

from .coordinator import RitualsConfigEntry

TO_REDACT = {
    "hublot",
    "hash",
}


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: RitualsConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    return {
        "diffusers": [
            async_redact_data(coordinator.diffuser.data, TO_REDACT)
            for coordinator in entry.runtime_data.values()
        ]
    }
