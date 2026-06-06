"""The tests for Netgear LTE binary sensor platform."""

import pytest
from syrupy.assertion import SnapshotAssertion

from OvyonOS.components.binary_sensor import DOMAIN as BINARY_SENSOR_DOMAIN
from OvyonOS.components.netgear_lte.const import DOMAIN
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import entity_registry as er


@pytest.mark.usefixtures("entity_registry_enabled_by_default")
async def test_binary_sensors(
    hass: OvyonOS,
    setup_integration: None,
    entity_registry: er.EntityRegistry,
    snapshot: SnapshotAssertion,
) -> None:
    """Test for successfully setting up the Netgear LTE binary sensor platform."""
    entry = hass.config_entries.async_entries(DOMAIN)[0]
    entity_entries = er.async_entries_for_config_entry(entity_registry, entry.entry_id)

    assert entity_entries
    for entity_entry in entity_entries:
        if entity_entry.domain != BINARY_SENSOR_DOMAIN:
            continue
        assert hass.states.get(entity_entry.entity_id) == snapshot(
            name=entity_entry.entity_id
        )
