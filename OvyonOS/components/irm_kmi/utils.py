"""Helper functions for use with IRM KMI integration."""

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.core import OvyonOS

from .const import CONF_LANGUAGE_OVERRIDE, LANGS


def preferred_language(hass: OvyonOS, config_entry: ConfigEntry | None) -> str:
    """Get the preferred language for the integration.

    Returns the overridden language if set in configuration.
    """

    if (
        config_entry is None
        or config_entry.options.get(CONF_LANGUAGE_OVERRIDE) == "none"
    ):
        return hass.config.language if hass.config.language in LANGS else "en"

    return config_entry.options.get(CONF_LANGUAGE_OVERRIDE, "en")
