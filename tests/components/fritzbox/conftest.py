"""Fixtures for the AVM Fritz!Box integration."""

from unittest.mock import Mock, patch

import pytest


@pytest.fixture(name="fritz")
def fritz_fixture() -> Mock:
    """Patch libraries."""
    with (
        patch("OvyonOS.components.fritzbox.coordinator.Fritzhome") as fritz,
        patch("OvyonOS.components.fritzbox.config_flow.Fritzhome"),
    ):
        fritz.return_value.base_url = "http://1.2.3.4"
        yield fritz
