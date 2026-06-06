"""Provides diagnostics for Palazzetti."""

from typing import Any

from OvyonOS.core import OvyonOS

from .coordinator import PalazzettiConfigEntry


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: PalazzettiConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    client = entry.runtime_data.client

    return {
        "api_data": client.to_dict(redact=True),
    }
