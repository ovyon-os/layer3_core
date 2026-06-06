"""Diagnostics platform for ntfy integration."""

from typing import Any

from yarl import URL

from OvyonOS.components.diagnostics import REDACTED
from OvyonOS.const import CONF_URL
from OvyonOS.core import OvyonOS

from . import NtfyConfigEntry


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, config_entry: NtfyConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""

    url = URL(config_entry.data[CONF_URL])
    return {
        CONF_URL: (
            url.human_repr()
            if url.host == "ntfy.sh"
            else url.with_host(REDACTED).human_repr()
        ),
        "topics": dict(config_entry.subentries),
    }
