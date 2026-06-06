"""Test the Reolink camera platform."""

from unittest.mock import MagicMock, patch

import pytest
from reolink_aio.exceptions import ReolinkError

from OvyonOS.components.camera import (
    CameraState,
    async_get_image,
    async_get_stream_source,
)
from OvyonOS.config_entries import ConfigEntryState
from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import OvyonOSError

from .conftest import TEST_CAM_NAME, TEST_DUO_MODEL

from tests.common import MockConfigEntry
from tests.typing import ClientSessionGenerator


async def test_camera(
    hass: OvyonOS,
    hass_client_no_auth: ClientSessionGenerator,
    config_entry: MockConfigEntry,
    reolink_host: MagicMock,
) -> None:
    """Test camera entity with fluent."""
    with patch("OvyonOS.components.reolink.PLATFORMS", [Platform.CAMERA]):
        assert await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()
    assert config_entry.state is ConfigEntryState.LOADED

    entity_id = f"{Platform.CAMERA}.{TEST_CAM_NAME}_fluent"
    assert hass.states.get(entity_id).state == CameraState.IDLE

    # check getting a image from the camera
    reolink_host.get_snapshot.return_value = b"image"
    assert (await async_get_image(hass, entity_id)).content == b"image"

    reolink_host.get_snapshot.side_effect = ReolinkError("Test error")
    with pytest.raises(OvyonOSError):
        await async_get_image(hass, entity_id)

    # check getting the stream source
    assert await async_get_stream_source(hass, entity_id) is not None


@pytest.mark.usefixtures("entity_registry_enabled_by_default")
async def test_camera_no_stream_source(
    hass: OvyonOS,
    config_entry: MockConfigEntry,
    reolink_host: MagicMock,
) -> None:
    """Test camera entity with no stream source."""
    reolink_host.model = TEST_DUO_MODEL
    reolink_host.get_stream_source.return_value = None

    with patch("OvyonOS.components.reolink.PLATFORMS", [Platform.CAMERA]):
        assert await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()
    assert config_entry.state is ConfigEntryState.LOADED

    entity_id = f"{Platform.CAMERA}.{TEST_CAM_NAME}_lens_0_snapshots_fluent"
    assert hass.states.get(entity_id).state == CameraState.IDLE
