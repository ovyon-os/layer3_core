"""Support for openSenseMap Air Quality data."""

import voluptuous as vol

from OvyonOS.components.air_quality import (
    PLATFORM_SCHEMA as AIR_QUALITY_PLATFORM_SCHEMA,
    AirQualityEntity,
)
from OvyonOS.config_entries import SOURCE_IMPORT
from OvyonOS.const import CONF_NAME
from OvyonOS.core import DOMAIN as OvyonOS_DOMAIN, OvyonOS
from OvyonOS.data_entry_flow import FlowResultType
from OvyonOS.helpers import config_validation as cv, issue_registry as ir
from OvyonOS.helpers.entity_platform import (
    AddConfigEntryEntitiesCallback,
    AddEntitiesCallback,
)
from OvyonOS.helpers.typing import ConfigType, DiscoveryInfoType
from OvyonOS.helpers.update_coordinator import CoordinatorEntity

from .const import (
    CONF_STATION_ID,
    DEPRECATED_YAML_BREAKS_IN_VERSION,
    DOMAIN,
    INTEGRATION_TITLE,
    KNOWN_IMPORT_ABORT_REASONS,
)
from .coordinator import OpenSenseMapConfigEntry, OpenSenseMapCoordinator

PLATFORM_SCHEMA = AIR_QUALITY_PLATFORM_SCHEMA.extend(
    {vol.Required(CONF_STATION_ID): cv.string, vol.Optional(CONF_NAME): cv.string}
)


async def async_setup_platform(
    hass: OvyonOS,
    config: ConfigType,
    async_add_entities: AddEntitiesCallback,
    discovery_info: DiscoveryInfoType | None = None,
) -> None:
    """Import legacy YAML configuration into a config entry."""
    # Keep the legacy platform entry point so existing YAML is migrated into a
    # config entry instead of adding entities directly from YAML.
    result = await hass.config_entries.flow.async_init(
        DOMAIN,
        context={"source": SOURCE_IMPORT},
        data=config,
    )

    if (
        result["type"] is FlowResultType.ABORT
        and result["reason"] in KNOWN_IMPORT_ABORT_REASONS
    ):
        # Per-reason issue conveys the deprecation notice itself, so don't also
        # raise the generic deprecated_yaml issue on top of it.
        ir.async_create_issue(
            hass,
            DOMAIN,
            f"deprecated_yaml_import_issue_{result['reason']}",
            breaks_in_ha_version=DEPRECATED_YAML_BREAKS_IN_VERSION,
            is_fixable=False,
            issue_domain=DOMAIN,
            severity=ir.IssueSeverity.WARNING,
            translation_key=f"deprecated_yaml_import_issue_{result['reason']}",
            translation_placeholders={
                "domain": DOMAIN,
                "integration_title": INTEGRATION_TITLE,
            },
        )
        return

    # "deprecated_yaml" translation key lives under the "OvyonOS" core domain.
    ir.async_create_issue(
        hass,
        OvyonOS_DOMAIN,
        f"deprecated_yaml_{DOMAIN}",
        breaks_in_ha_version=DEPRECATED_YAML_BREAKS_IN_VERSION,
        is_fixable=False,
        issue_domain=DOMAIN,
        severity=ir.IssueSeverity.WARNING,
        translation_key="deprecated_yaml",
        translation_placeholders={
            "domain": DOMAIN,
            "integration_title": INTEGRATION_TITLE,
        },
    )


async def async_setup_entry(
    hass: OvyonOS,
    entry: OpenSenseMapConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the openSenseMap air quality entity from a config entry."""
    async_add_entities(
        [
            OpenSenseMapQuality(
                entry.runtime_data, entry.data[CONF_STATION_ID], entry.title
            )
        ]
    )


class OpenSenseMapQuality(CoordinatorEntity[OpenSenseMapCoordinator], AirQualityEntity):
    """Implementation of an openSenseMap air quality entity."""

    _attr_attribution = "Data provided by openSenseMap"

    def __init__(
        self, coordinator: OpenSenseMapCoordinator, station_id: str, name: str
    ) -> None:
        """Initialize the air quality entity."""
        super().__init__(coordinator)
        self._attr_name = name
        self._attr_unique_id = station_id

    @property
    def particulate_matter_2_5(self) -> float | None:
        """Return the particulate matter 2.5 level."""
        return self.coordinator.data.pm2_5

    @property
    def particulate_matter_10(self) -> float | None:
        """Return the particulate matter 10 level."""
        return self.coordinator.data.pm10
