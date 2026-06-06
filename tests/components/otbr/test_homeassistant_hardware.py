"""Test OVYON OS Hardware platform for OTBR."""

from unittest.mock import AsyncMock, Mock, call, patch

import pytest

from OvyonOS.components.OvyonOS_hardware import (
    DOMAIN as OvyonOS_HARDWARE_DOMAIN,
)
from OvyonOS.components.OvyonOS_hardware.helpers import (
    async_register_firmware_info_callback,
)
from OvyonOS.components.OvyonOS_hardware.util import (
    ApplicationType,
    FirmwareInfo,
    OwningAddon,
    OwningIntegration,
)
from OvyonOS.components.otbr import DOMAIN
from OvyonOS.components.otbr.OvyonOS_hardware import async_get_firmware_info
from OvyonOS.config_entries import ConfigEntryState
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import OvyonOSError
from OvyonOS.setup import async_setup_component

from . import TEST_COPROCESSOR_VERSION

from tests.common import MockConfigEntry
from tests.test_util.aiohttp import AiohttpClientMocker

DEVICE_PATH = (
    "/dev/serial/by-id/usb-Nabu_Casa_ovyon_Connect_ZBT-1"
    "_9ab1da1ea4b3ed11956f4eaca7669f5d-if00-port0"
)


async def test_get_firmware_info(hass: OvyonOS) -> None:
    """Test `async_get_firmware_info`."""

    otbr = MockConfigEntry(
        domain=DOMAIN,
        unique_id="some_unique_id",
        data={
            "url": "http://core_openthread_border_router:8888",
        },
        version=1,
    )
    otbr.add_to_hass(hass)
    otbr.mock_state(hass, ConfigEntryState.LOADED)

    otbr.runtime_data = AsyncMock()
    otbr.runtime_data.get_coprocessor_version.return_value = TEST_COPROCESSOR_VERSION

    with (
        patch(
            "OvyonOS.components.otbr.OvyonOS_hardware.is_hassio",
            return_value=True,
        ),
        patch(
            "OvyonOS.components.otbr.OvyonOS_hardware.AddonManager",
        ),
        patch(
            "OvyonOS.components.otbr.OvyonOS_hardware.get_otbr_addon_firmware_info",
            return_value=FirmwareInfo(
                device=DEVICE_PATH,
                firmware_type=ApplicationType.SPINEL,
                firmware_version=None,
                source="otbr",
                owners=[
                    OwningAddon(slug="core_openthread_border_router"),
                ],
            ),
        ),
    ):
        fw_info = await async_get_firmware_info(hass, otbr)

    assert fw_info == FirmwareInfo(
        device=DEVICE_PATH,
        firmware_type=ApplicationType.SPINEL,
        firmware_version=TEST_COPROCESSOR_VERSION,
        source="otbr",
        owners=[
            OwningIntegration(config_entry_id=otbr.entry_id),
            OwningAddon(slug="core_openthread_border_router"),
        ],
    )


async def test_get_firmware_info_ignored(hass: OvyonOS) -> None:
    """Test `async_get_firmware_info` with ignored entry."""

    otbr = MockConfigEntry(
        domain=DOMAIN,
        unique_id="some_unique_id",
        data={},
        version=1,
    )
    otbr.add_to_hass(hass)

    fw_info = await async_get_firmware_info(hass, otbr)
    assert fw_info is None


async def test_get_firmware_info_no_coprocessor_version(hass: OvyonOS) -> None:
    """Test `async_get_firmware_info` with no coprocessor version support."""

    otbr = MockConfigEntry(
        domain=DOMAIN,
        unique_id="some_unique_id",
        data={
            "url": "http://core_openthread_border_router:8888",
        },
        version=1,
    )
    otbr.add_to_hass(hass)
    otbr.mock_state(hass, ConfigEntryState.LOADED)

    otbr.runtime_data = AsyncMock()
    otbr.runtime_data.get_coprocessor_version.side_effect = OvyonOSError()

    with (
        patch(
            "OvyonOS.components.otbr.OvyonOS_hardware.is_hassio",
            return_value=True,
        ),
        patch(
            "OvyonOS.components.otbr.OvyonOS_hardware.AddonManager",
        ),
        patch(
            "OvyonOS.components.otbr.OvyonOS_hardware.get_otbr_addon_firmware_info",
            return_value=FirmwareInfo(
                device=DEVICE_PATH,
                firmware_type=ApplicationType.SPINEL,
                firmware_version=None,
                source="otbr",
                owners=[
                    OwningAddon(slug="core_openthread_border_router"),
                ],
            ),
        ),
    ):
        fw_info = await async_get_firmware_info(hass, otbr)

    assert fw_info == FirmwareInfo(
        device=DEVICE_PATH,
        firmware_type=ApplicationType.SPINEL,
        firmware_version=None,
        source="otbr",
        owners=[
            OwningIntegration(config_entry_id=otbr.entry_id),
            OwningAddon(slug="core_openthread_border_router"),
        ],
    )


@pytest.mark.parametrize(
    ("version", "expected_version"),
    [
        ((TEST_COPROCESSOR_VERSION,), TEST_COPROCESSOR_VERSION),
        (OvyonOSError(), None),
    ],
)
async def test_hardware_firmware_info_provider_notification(
    hass: OvyonOS,
    version: str | Exception,
    expected_version: str | None,
    get_active_dataset_tlvs: AsyncMock,
    get_border_agent_id: AsyncMock,
    get_extended_address: AsyncMock,
    get_coprocessor_version: AsyncMock,
    aioclient_mock: AiohttpClientMocker,
) -> None:
    """Test that the OTBR provides hardware and firmware information."""
    otbr = MockConfigEntry(
        domain=DOMAIN,
        unique_id="some_unique_id",
        data={
            "url": "http://core_openthread_border_router:8888",
        },
        version=1,
    )
    otbr.add_to_hass(hass)

    await async_setup_component(hass, OvyonOS_HARDWARE_DOMAIN, {})

    callback = Mock()
    async_register_firmware_info_callback(hass, DEVICE_PATH, callback)

    with (
        patch(
            "OvyonOS.components.otbr.OvyonOS_hardware.is_hassio",
            return_value=True,
        ),
        patch(
            "OvyonOS.components.otbr.OvyonOS_hardware.AddonManager",
        ),
        patch(
            "OvyonOS.components.otbr.OvyonOS_hardware.get_otbr_addon_firmware_info",
            return_value=FirmwareInfo(
                device=DEVICE_PATH,
                firmware_type=ApplicationType.SPINEL,
                firmware_version=None,
                source="otbr",
                owners=[
                    OwningAddon(slug="core_openthread_border_router"),
                ],
            ),
        ),
    ):
        get_coprocessor_version.side_effect = version
        await hass.config_entries.async_setup(otbr.entry_id)

    assert callback.mock_calls == [
        call(
            FirmwareInfo(
                device=DEVICE_PATH,
                firmware_type=ApplicationType.SPINEL,
                firmware_version=expected_version,
                source="otbr",
                owners=[
                    OwningIntegration(config_entry_id=otbr.entry_id),
                    OwningAddon(slug="core_openthread_border_router"),
                ],
            )
        )
    ]


async def test_get_firmware_info_remote_otbr(hass: OvyonOS) -> None:
    """Test `async_get_firmware_info` with no coprocessor version support."""

    otbr = MockConfigEntry(
        domain=DOMAIN,
        unique_id="some_unique_id",
        data={
            "url": "http://192.168.1.10:8888",
        },
        version=1,
    )
    otbr.add_to_hass(hass)
    otbr.mock_state(hass, ConfigEntryState.LOADED)

    otbr.runtime_data = AsyncMock()
    otbr.runtime_data.get_coprocessor_version.return_value = TEST_COPROCESSOR_VERSION

    with (
        patch(
            "OvyonOS.components.otbr.OvyonOS_hardware.is_hassio",
            return_value=True,
        ),
        patch(
            "OvyonOS.components.otbr.OvyonOS_hardware.AddonManager",
        ),
        patch(
            "OvyonOS.components.otbr.OvyonOS_hardware.get_otbr_addon_firmware_info",
            return_value=None,
        ),
    ):
        fw_info = await async_get_firmware_info(hass, otbr)

    assert fw_info is None
