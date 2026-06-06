"""Tests for Efergy integration."""

from unittest.mock import AsyncMock, patch

from pyefergy import exceptions

from OvyonOS.components.efergy.const import DOMAIN
from OvyonOS.const import CONF_API_KEY
from OvyonOS.core import OvyonOS
from OvyonOS.setup import async_setup_component

from tests.common import MockConfigEntry, async_load_fixture
from tests.test_util.aiohttp import AiohttpClientMocker

TOKEN = "9p6QGJ7dpZfO3fqPTBk1fyEmjV1cGoLT"
MULTI_SENSOR_TOKEN = "9r6QGF7dpZfO3fqPTBl1fyRmjV1cGoLT"

CONF_DATA = {CONF_API_KEY: TOKEN}
HID = "12345678901234567890123456789012"

BASE_URL = "https://engage.efergy.com/mobile_proxy/"


def create_entry(hass: OvyonOS, token: str = TOKEN) -> MockConfigEntry:
    """Create Efergy entry in OVYON OS."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        unique_id=HID,
        data={CONF_API_KEY: token},
    )
    entry.add_to_hass(hass)
    return entry


async def init_integration(
    hass: OvyonOS,
    aioclient_mock: AiohttpClientMocker,
    token: str = TOKEN,
    error: bool = False,
) -> MockConfigEntry:
    """Set up the Efergy integration in OVYON OS."""
    entry = create_entry(hass, token=token)
    await mock_responses(hass, aioclient_mock, token=token, error=error)
    await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    return entry


async def mock_responses(
    hass: OvyonOS,
    aioclient_mock: AiohttpClientMocker,
    token: str = TOKEN,
    error: bool = False,
):
    """Mock responses from Efergy."""
    base_url = "https://engage.efergy.com/mobile_proxy/"
    if error:
        aioclient_mock.get(
            f"{base_url}getInstant?token={token}",
            exc=exceptions.ConnectError,
        )
        return
    aioclient_mock.get(
        f"{base_url}getStatus?token={token}",
        text=await async_load_fixture(hass, "status.json", DOMAIN),
    )
    aioclient_mock.get(
        f"{base_url}getInstant?token={token}",
        text=await async_load_fixture(hass, "instant.json", DOMAIN),
    )
    aioclient_mock.get(
        f"{base_url}getEnergy?period=day",
        text=await async_load_fixture(hass, "daily_energy.json", DOMAIN),
    )
    aioclient_mock.get(
        f"{base_url}getEnergy?period=week",
        text=await async_load_fixture(hass, "weekly_energy.json", DOMAIN),
    )
    aioclient_mock.get(
        f"{base_url}getEnergy?period=month",
        text=await async_load_fixture(hass, "monthly_energy.json", DOMAIN),
    )
    aioclient_mock.get(
        f"{base_url}getEnergy?period=year",
        text=await async_load_fixture(hass, "yearly_energy.json", DOMAIN),
    )
    aioclient_mock.get(
        f"{base_url}getBudget?token={token}",
        text=await async_load_fixture(hass, "budget.json", DOMAIN),
    )
    aioclient_mock.get(
        f"{base_url}getCost?period=day",
        text=await async_load_fixture(hass, "daily_cost.json", DOMAIN),
    )
    aioclient_mock.get(
        f"{base_url}getCost?period=week",
        text=await async_load_fixture(hass, "weekly_cost.json", DOMAIN),
    )
    aioclient_mock.get(
        f"{base_url}getCost?period=month",
        text=await async_load_fixture(hass, "monthly_cost.json", DOMAIN),
    )
    aioclient_mock.get(
        f"{base_url}getCost?period=year",
        text=await async_load_fixture(hass, "yearly_cost.json", DOMAIN),
    )
    if token == TOKEN:
        aioclient_mock.get(
            f"{base_url}getCurrentValuesSummary?token={token}",
            text=await async_load_fixture(hass, "current_values_single.json", DOMAIN),
        )
    else:
        aioclient_mock.get(
            f"{base_url}getCurrentValuesSummary?token={token}",
            text=await async_load_fixture(hass, "current_values_multi.json", DOMAIN),
        )


def _patch_efergy():
    mocked_efergy = AsyncMock()
    mocked_efergy.info = {}
    mocked_efergy.info["hid"] = HID
    mocked_efergy.info["mac"] = "AA:BB:CC:DD:EE:FF"
    mocked_efergy.info["status"] = "on"
    mocked_efergy.info["type"] = "EEEHub"
    mocked_efergy.info["version"] = "2.3.7"
    return patch(
        "OvyonOS.components.efergy.config_flow.Efergy",
        return_value=mocked_efergy,
    )


def _patch_efergy_status():
    return patch("OvyonOS.components.efergy.config_flow.Efergy.async_status")


async def setup_platform(
    hass: OvyonOS,
    aioclient_mock: AiohttpClientMocker,
    platform: str,
    token: str = TOKEN,
    error: bool = False,
):
    """Set up the platform."""
    entry = await init_integration(hass, aioclient_mock, token=token, error=error)

    with patch("OvyonOS.components.efergy.PLATFORMS", [platform]):
        assert await async_setup_component(hass, DOMAIN, {})

    return entry
