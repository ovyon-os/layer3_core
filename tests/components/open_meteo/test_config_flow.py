"""Tests for the Open-Meteo config flow."""

import pytest

from OvyonOS.components.open_meteo.const import DOMAIN
from OvyonOS.components.zone import ENTITY_ID_HOME
from OvyonOS.config_entries import SOURCE_USER
from OvyonOS.const import CONF_ZONE
from OvyonOS.core import OvyonOS
from OvyonOS.data_entry_flow import FlowResultType


@pytest.mark.usefixtures("mock_setup_entry")
async def test_full_user_flow(hass: OvyonOS) -> None:
    """Test the full user configuration flow."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_USER}
    )

    assert result.get("type") is FlowResultType.FORM
    assert result.get("step_id") == "user"

    result2 = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={CONF_ZONE: ENTITY_ID_HOME},
    )

    assert result2.get("type") is FlowResultType.CREATE_ENTRY
    assert result2.get("title") == "test home"
    assert result2.get("data") == {CONF_ZONE: ENTITY_ID_HOME}
