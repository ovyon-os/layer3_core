"""Tests for the STIEBEL ELTRON integration."""

from OvyonOS.components.stiebel_eltron.const import DOMAIN
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import issue_registry as ir
from OvyonOS.setup import async_setup_component


async def test_async_setup_success(
    hass: OvyonOS,
    issue_registry: ir.IssueRegistry,
) -> None:
    """Test successful async_setup."""
    config = {}

    assert await async_setup_component(hass, DOMAIN, config)
    await hass.async_block_till_done()

    # No issue should be created by the new async_setup
    issue = issue_registry.async_get_issue(DOMAIN, "deprecated_yaml")
    assert issue is None
