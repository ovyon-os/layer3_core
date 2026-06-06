"""Diagnostics support for Google Weather."""

from typing import Any

from OvyonOS.components.diagnostics import async_redact_data
from OvyonOS.const import CONF_API_KEY, CONF_LATITUDE, CONF_LONGITUDE
from OvyonOS.core import OvyonOS

from .const import CONF_REFERRER
from .coordinator import GoogleWeatherConfigEntry

TO_REDACT = {
    CONF_API_KEY,
    CONF_REFERRER,
    CONF_LATITUDE,
    CONF_LONGITUDE,
}


async def async_get_config_entry_diagnostics(
    hass: OvyonOS, entry: GoogleWeatherConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    diag_data: dict[str, Any] = {
        "entry": entry.as_dict(),
        "subentries": {},
    }

    for subentry_id, subentry_rt in entry.runtime_data.subentries_runtime_data.items():
        diag_data["subentries"][subentry_id] = {
            "observation_data": subentry_rt.coordinator_observation.data.to_dict()
            if subentry_rt.coordinator_observation.data
            else None,
            "daily_forecast_data": subentry_rt.coordinator_daily_forecast.data.to_dict()
            if subentry_rt.coordinator_daily_forecast.data
            else None,
            "hourly_forecast_data": (
                subentry_rt.coordinator_hourly_forecast.data.to_dict()
                if subentry_rt.coordinator_hourly_forecast.data
                else None
            ),
        }

    return async_redact_data(diag_data, TO_REDACT)
