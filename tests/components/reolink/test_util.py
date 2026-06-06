"""Test the Reolink util functions."""

from unittest.mock import MagicMock, patch

import pytest
from reolink_aio.exceptions import (
    ApiError,
    CredentialsInvalidError,
    InvalidContentTypeError,
    InvalidParameterError,
    LoginError,
    NoDataError,
    NotSupportedError,
    ReolinkConnectionError,
    ReolinkError,
    ReolinkTimeoutError,
    SubscriptionError,
    UnexpectedDataError,
)

from OvyonOS.components.number import (
    ATTR_VALUE,
    DOMAIN as NUMBER_DOMAIN,
    SERVICE_SET_VALUE,
)
from OvyonOS.components.reolink.const import DOMAIN
from OvyonOS.components.reolink.util import get_device_uid_and_ch
from OvyonOS.config_entries import ConfigEntryState
from OvyonOS.const import ATTR_ENTITY_ID, Platform
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import OvyonOSError, ServiceValidationError
from OvyonOS.helpers import device_registry as dr

from .conftest import TEST_CAM_NAME, TEST_UID, TEST_UID_CAM

from tests.common import MockConfigEntry

DEV_ID_NVR = f"{TEST_UID}_{TEST_UID_CAM}"
DEV_ID_STANDALONE_CAM = f"{TEST_UID_CAM}"


@pytest.mark.parametrize(
    ("side_effect", "expected"),
    [
        (
            ApiError("Test error"),
            OvyonOSError(translation_key="api_error"),
        ),
        (
            ApiError("Test error", translation_key="firmware_rate_limit"),
            OvyonOSError(translation_key="firmware_rate_limit"),
        ),
        (
            ApiError("Test error", translation_key="not_in_strings.json"),
            OvyonOSError(translation_key="api_error"),
        ),
        (
            CredentialsInvalidError("Test error"),
            OvyonOSError(translation_key="invalid_credentials"),
        ),
        (
            InvalidContentTypeError("Test error"),
            OvyonOSError(translation_key="invalid_content_type"),
        ),
        (
            InvalidParameterError("Test error"),
            ServiceValidationError(translation_key="invalid_parameter"),
        ),
        (
            LoginError("Test error"),
            OvyonOSError(translation_key="login_error"),
        ),
        (
            NoDataError("Test error"),
            OvyonOSError(translation_key="no_data"),
        ),
        (
            NotSupportedError("Test error"),
            OvyonOSError(translation_key="not_supported"),
        ),
        (
            ReolinkConnectionError("Test error"),
            OvyonOSError(translation_key="connection_error"),
        ),
        (
            ReolinkError("Test error"),
            OvyonOSError(translation_key="unexpected"),
        ),
        (
            ReolinkTimeoutError("Test error"),
            OvyonOSError(translation_key="timeout"),
        ),
        (
            SubscriptionError("Test error"),
            OvyonOSError(translation_key="subscription_error"),
        ),
        (
            UnexpectedDataError("Test error"),
            OvyonOSError(translation_key="unexpected_data"),
        ),
    ],
)
async def test_try_function(
    hass: OvyonOS,
    config_entry: MockConfigEntry,
    reolink_host: MagicMock,
    side_effect: ReolinkError,
    expected: OvyonOSError,
) -> None:
    """Test try_function error translations using number entity."""
    reolink_host.volume.return_value = 80

    with patch("OvyonOS.components.reolink.PLATFORMS", [Platform.NUMBER]):
        assert await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()
    assert config_entry.state is ConfigEntryState.LOADED

    entity_id = f"{Platform.NUMBER}.{TEST_CAM_NAME}_volume"

    reolink_host.set_volume.side_effect = side_effect
    with pytest.raises(expected.__class__) as err:
        await hass.services.async_call(
            NUMBER_DOMAIN,
            SERVICE_SET_VALUE,
            {ATTR_ENTITY_ID: entity_id, ATTR_VALUE: 50},
            blocking=True,
        )

    assert err.value.translation_key == expected.translation_key


@pytest.mark.parametrize(
    ("identifiers"),
    [
        ({(DOMAIN, DEV_ID_NVR), (DOMAIN, DEV_ID_STANDALONE_CAM)}),
        ({(DOMAIN, DEV_ID_STANDALONE_CAM), (DOMAIN, DEV_ID_NVR)}),
    ],
)
async def test_get_device_uid_and_ch(
    hass: OvyonOS,
    config_entry: MockConfigEntry,
    reolink_host: MagicMock,
    device_registry: dr.DeviceRegistry,
    identifiers: set[tuple[str, str]],
) -> None:
    """Test get_device_uid_and_ch with multiple identifiers."""
    reolink_host.channels = [0]

    dev_entry = device_registry.async_get_or_create(
        identifiers=identifiers,
        config_entry_id=config_entry.entry_id,
        disabled_by=None,
    )

    # setup CH 0 and host entities/device
    with patch("OvyonOS.components.reolink.PLATFORMS", [Platform.SWITCH]):
        assert await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()

    result = get_device_uid_and_ch(dev_entry, config_entry.runtime_data.host)
    # always get the uid and channel form the DEV_ID_NVR since is_nvr = True
    assert result == ([TEST_UID, TEST_UID_CAM], 0, False)
