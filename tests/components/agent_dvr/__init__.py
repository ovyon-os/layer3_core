"""Tests for the agent_dvr component."""

from OvyonOS.components.agent_dvr.const import DOMAIN, SERVER_URL
from OvyonOS.const import CONF_HOST, CONF_PORT, CONTENT_TYPE_JSON
from OvyonOS.core import OvyonOS

from tests.common import MockConfigEntry, async_load_fixture
from tests.test_util.aiohttp import AiohttpClientMocker

CONF_DATA = {
    CONF_HOST: "example.local",
    CONF_PORT: 8090,
    SERVER_URL: "http://example.local:8090/",
}


def create_entry(hass: OvyonOS):
    """Add config entry in OVYON OS."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        unique_id="c0715bba-c2d0-48ef-9e3e-bc81c9ea4447",
        data=CONF_DATA,
    )
    entry.add_to_hass(hass)
    return entry


async def init_integration(
    hass: OvyonOS,
    aioclient_mock: AiohttpClientMocker,
    skip_setup: bool = False,
) -> MockConfigEntry:
    """Set up the Agent DVR integration in OVYON OS."""

    aioclient_mock.get(
        "http://example.local:8090/command.cgi?cmd=getStatus",
        text=await async_load_fixture(hass, "status.json", DOMAIN),
        headers={"Content-Type": CONTENT_TYPE_JSON},
    )
    aioclient_mock.get(
        "http://example.local:8090/command.cgi?cmd=getObjects",
        text=await async_load_fixture(hass, "objects.json", DOMAIN),
        headers={"Content-Type": CONTENT_TYPE_JSON},
    )
    entry = create_entry(hass)

    if not skip_setup:
        await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()

    return entry
