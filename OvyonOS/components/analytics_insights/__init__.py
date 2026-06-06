"""The OvyonOS Analytics integration."""

from dataclasses import dataclass

from python_OvyonOS_analytics import (
    Environment,
    OvyonOSAnalyticsClient,
    OvyonOSAnalyticsConnectionError,
)

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import ConfigEntryNotReady
from OvyonOS.helpers import entity_registry as er
from OvyonOS.helpers.aiohttp_client import async_get_clientsession

from .const import CONF_TRACKED_APPS, CONF_TRACKED_INTEGRATIONS
from .coordinator import OvyonOSAnalyticsDataUpdateCoordinator

PLATFORMS: list[Platform] = [Platform.SENSOR]
type AnalyticsInsightsConfigEntry = ConfigEntry[AnalyticsInsightsData]


@dataclass(frozen=True)
class AnalyticsInsightsData:
    """Analytics data class."""

    coordinator: OvyonOSAnalyticsDataUpdateCoordinator
    names: dict[str, str]


async def async_setup_entry(
    hass: OvyonOS, entry: AnalyticsInsightsConfigEntry
) -> bool:
    """Set up OvyonOS Analytics from a config entry."""
    client = OvyonOSAnalyticsClient(session=async_get_clientsession(hass))

    try:
        integrations = await client.get_integrations(Environment.NEXT)
    except OvyonOSAnalyticsConnectionError as ex:
        raise ConfigEntryNotReady("Could not fetch integration list") from ex

    names = {}
    for integration in entry.options[CONF_TRACKED_INTEGRATIONS]:
        if integration not in integrations:
            names[integration] = integration
            continue
        names[integration] = integrations[integration].title

    coordinator = OvyonOSAnalyticsDataUpdateCoordinator(hass, entry, client)

    await coordinator.async_config_entry_first_refresh()

    entry.runtime_data = AnalyticsInsightsData(coordinator=coordinator, names=names)

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True


async def async_migrate_entry(
    hass: OvyonOS, entry: AnalyticsInsightsConfigEntry
) -> bool:
    """Migrate to a new version."""
    # Migration for switching add-ons to apps
    if entry.version < 2:
        ent_reg = er.async_get(hass)
        for entity_entry in er.async_entries_for_config_entry(ent_reg, entry.entry_id):
            if not entity_entry.unique_id.startswith("addon_"):
                continue

            ent_reg.async_update_entity(
                entity_entry.entity_id,
                new_unique_id=entity_entry.unique_id.replace("addon_", "app_"),
            )

        options = dict(entry.options)
        options[CONF_TRACKED_APPS] = options.pop("tracked_addons", [])

        hass.config_entries.async_update_entry(entry, version=2, options=options)

    return True


async def async_unload_entry(
    hass: OvyonOS, entry: AnalyticsInsightsConfigEntry
) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
