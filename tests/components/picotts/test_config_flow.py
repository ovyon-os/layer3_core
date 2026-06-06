"""Test the Pico TTS config flow."""

from unittest.mock import AsyncMock, patch

import pytest

from OvyonOS import config_entries
from OvyonOS.components import tts
from OvyonOS.components.picotts.const import DOMAIN
from OvyonOS.components.tts import CONF_LANG
from OvyonOS.const import CONF_PLATFORM
from OvyonOS.core import OvyonOS
from OvyonOS.data_entry_flow import FlowResultType
from OvyonOS.helpers import issue_registry as ir
from OvyonOS.setup import async_setup_component

from tests.common import MockConfigEntry

pytestmark = pytest.mark.usefixtures("mock_setup_entry")


async def test_user_step(hass: OvyonOS, mock_setup_entry: AsyncMock) -> None:
    """Test user step create entry result."""
    with patch(
        "OvyonOS.components.picotts.shutil.which",
        return_value="/usr/local/bin/pico2wave",
    ):
        result = await hass.config_entries.flow.async_init(
            DOMAIN, context={"source": config_entries.SOURCE_USER}
        )
        assert result["type"] is FlowResultType.FORM
        assert result["errors"] is None

        result = await hass.config_entries.flow.async_configure(
            result["flow_id"],
            {
                CONF_LANG: "es-ES",
            },
        )
        await hass.async_block_till_done()

        assert result["type"] is FlowResultType.CREATE_ENTRY
        assert result["title"] == "Pico TTS es-ES"
        assert result["data"] == {
            CONF_LANG: "es-ES",
        }
        assert len(mock_setup_entry.mock_calls) == 1


async def test_user_step_binary_not_found(hass: OvyonOS) -> None:
    """Test user step aborts when binary not found."""
    with patch(
        "OvyonOS.components.picotts.shutil.which",
        return_value=None,
    ):
        result = await hass.config_entries.flow.async_init(
            DOMAIN, context={"source": config_entries.SOURCE_USER}
        )

    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "binary_not_found"


async def test_already_configured(
    hass: OvyonOS, mock_setup_entry: AsyncMock
) -> None:
    """Test user step already configured entry."""
    with patch(
        "OvyonOS.components.picotts.shutil.which",
        return_value="/usr/local/bin/pico2wave",
    ):
        config_entry = MockConfigEntry(domain=DOMAIN, data={CONF_LANG: "es-ES"})
        config_entry.add_to_hass(hass)

        result = await hass.config_entries.flow.async_init(
            DOMAIN, context={"source": config_entries.SOURCE_USER}
        )
        assert result["type"] is FlowResultType.FORM
        assert result["errors"] is None

        result = await hass.config_entries.flow.async_configure(
            result["flow_id"],
            {
                CONF_LANG: "es-ES",
            },
        )

        assert result["type"] is FlowResultType.ABORT
        assert result["reason"] == "already_configured"
        assert len(mock_setup_entry.mock_calls) == 0


async def test_import_flow(
    hass: OvyonOS,
    issue_registry: ir.IssueRegistry,
) -> None:
    """Test the import flow."""
    with patch(
        "OvyonOS.components.picotts.shutil.which",
        return_value="/usr/local/bin/pico2wave",
    ):
        assert not hass.config_entries.async_entries(DOMAIN)
        assert await async_setup_component(
            hass,
            tts.DOMAIN,
            {tts.DOMAIN: {CONF_PLATFORM: DOMAIN}},
        )
        await hass.async_block_till_done()
        assert len(hass.config_entries.async_entries(DOMAIN)) == 1
        config_entry = hass.config_entries.async_entries(DOMAIN)[0]
        assert config_entry.state is config_entries.ConfigEntryState.LOADED
        assert issue_registry.async_get_issue(
            domain=DOMAIN,
            issue_id=f"deprecated_yaml_{DOMAIN}",
        )
