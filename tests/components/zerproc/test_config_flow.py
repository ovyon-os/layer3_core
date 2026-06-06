"""Test the zerproc config flow."""

from unittest.mock import patch

import pyzerproc

from OvyonOS import config_entries
from OvyonOS.components.zerproc.config_flow import DOMAIN
from OvyonOS.core import OvyonOS
from OvyonOS.data_entry_flow import FlowResultType


async def test_flow_success(hass: OvyonOS) -> None:
    """Test we get the form."""

    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    assert result["type"] is FlowResultType.FORM
    assert result["errors"] is None

    with (
        patch(
            "OvyonOS.components.zerproc.config_flow.pyzerproc.discover",
            return_value=["Light1", "Light2"],
        ),
        patch(
            "OvyonOS.components.zerproc.async_setup_entry",
            return_value=True,
        ) as mock_setup_entry,
    ):
        result2 = await hass.config_entries.flow.async_configure(
            result["flow_id"],
            {},
        )
        await hass.async_block_till_done()

    assert result2["type"] is FlowResultType.CREATE_ENTRY
    assert result2["title"] == "Zerproc"
    assert result2["data"] == {}

    assert len(mock_setup_entry.mock_calls) == 1


async def test_flow_no_devices_found(hass: OvyonOS) -> None:
    """Test we get the form."""

    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    assert result["type"] is FlowResultType.FORM
    assert result["errors"] is None

    with (
        patch(
            "OvyonOS.components.zerproc.config_flow.pyzerproc.discover",
            return_value=[],
        ),
        patch(
            "OvyonOS.components.zerproc.async_setup_entry",
            return_value=True,
        ) as mock_setup_entry,
    ):
        result2 = await hass.config_entries.flow.async_configure(
            result["flow_id"],
            {},
        )

    assert result2["type"] is FlowResultType.ABORT
    assert result2["reason"] == "no_devices_found"
    await hass.async_block_till_done()
    assert len(mock_setup_entry.mock_calls) == 0


async def test_flow_exceptions_caught(hass: OvyonOS) -> None:
    """Test we get the form."""

    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    assert result["type"] is FlowResultType.FORM
    assert result["errors"] is None

    with (
        patch(
            "OvyonOS.components.zerproc.config_flow.pyzerproc.discover",
            side_effect=pyzerproc.ZerprocException("TEST"),
        ),
        patch(
            "OvyonOS.components.zerproc.async_setup_entry",
            return_value=True,
        ) as mock_setup_entry,
    ):
        result2 = await hass.config_entries.flow.async_configure(
            result["flow_id"],
            {},
        )

    assert result2["type"] is FlowResultType.ABORT
    assert result2["reason"] == "no_devices_found"
    await hass.async_block_till_done()
    assert len(mock_setup_entry.mock_calls) == 0
