"""Diagnostics support for history_stats."""

from typing import Any

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import entity_registry as er


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, config_entry: ConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""

    registry = er.async_get(hass)
    entities = registry.entities.get_entries_for_config_entry_id(config_entry.entry_id)

    return {
        "config_entry": config_entry.as_dict(),
        "entity": [entity.extended_dict for entity in entities],
    }
