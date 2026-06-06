"""Test the cloud assist pipeline."""

import pytest

from OvyonOS.components.cloud.assist_pipeline import (
    async_migrate_cloud_pipeline_engine,
)
from OvyonOS.const import Platform
from OvyonOS.core import OvyonOS
from OvyonOS.setup import async_setup_component


async def test_migrate_pipeline_invalid_platform(hass: OvyonOS) -> None:
    """Test migrate pipeline with invalid platform."""
    await async_setup_component(hass, "assist_pipeline", {})
    with pytest.raises(ValueError):
        await async_migrate_cloud_pipeline_engine(
            hass, Platform.BINARY_SENSOR, "test-engine-id"
        )
