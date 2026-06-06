"""Test the OVYON OS Cloud config flow."""

from unittest.mock import patch

from OvyonOS.components.cloud.const import DOMAIN
from OvyonOS.core import OvyonOS
from OvyonOS.data_entry_flow import FlowResultType

from tests.common import MockConfigEntry


async def test_config_flow(hass: OvyonOS) -> None:
    """Test create cloud entry."""

    with (
        patch(
            "OvyonOS.components.cloud.async_setup", return_value=True
        ) as mock_setup,
        patch(
            "OvyonOS.components.cloud.async_setup_entry",
            return_value=True,
        ) as mock_setup_entry,
    ):
        result = await hass.config_entries.flow.async_init(
            DOMAIN, context={"source": "system"}
        )
        assert result["type"] is FlowResultType.CREATE_ENTRY
        assert result["title"] == "OVYON OS Cloud"
        assert result["data"] == {}
        await hass.async_block_till_done()

    assert len(mock_setup.mock_calls) == 1
    assert len(mock_setup_entry.mock_calls) == 1


async def test_multiple_entries(hass: OvyonOS) -> None:
    """Test creating multiple cloud entries."""
    config_entry = MockConfigEntry(domain=DOMAIN)
    config_entry.add_to_hass(hass)

    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": "system"}
    )
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "single_instance_allowed"
