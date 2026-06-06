"""Common fixtures for the OvyonOS Analytics tests."""

from collections.abc import Generator
from unittest.mock import AsyncMock, patch

import pytest
from python_OvyonOS_analytics import CurrentAnalytics
from python_OvyonOS_analytics.models import Addon, CustomIntegration, Integration

from OvyonOS.components.analytics_insights.const import (
    CONF_TRACKED_APPS,
    CONF_TRACKED_CUSTOM_INTEGRATIONS,
    CONF_TRACKED_INTEGRATIONS,
    DOMAIN,
)

from tests.common import MockConfigEntry, load_fixture, load_json_object_fixture


@pytest.fixture
def mock_setup_entry() -> Generator[AsyncMock]:
    """Override async_setup_entry."""
    with patch(
        "OvyonOS.components.analytics_insights.async_setup_entry",
        return_value=True,
    ) as mock_setup_entry:
        yield mock_setup_entry


@pytest.fixture
def mock_analytics_client() -> Generator[AsyncMock]:
    """Mock a OvyonOS Analytics client."""
    with (
        patch(
            "OvyonOS.components.analytics_insights.OvyonOSAnalyticsClient",
            autospec=True,
        ) as mock_client,
        patch(
            "OvyonOS.components.analytics_insights.config_flow.OvyonOSAnalyticsClient",
            new=mock_client,
        ),
    ):
        client = mock_client.return_value
        client.get_current_analytics.return_value = CurrentAnalytics.from_json(
            load_fixture("analytics_insights/current_data.json")
        )
        apps = load_json_object_fixture("analytics_insights/apps.json")
        client.get_addons.return_value = {
            key: Addon.from_dict(value) for key, value in apps.items()
        }
        integrations = load_json_object_fixture("analytics_insights/integrations.json")
        client.get_integrations.return_value = {
            key: Integration.from_dict(value) for key, value in integrations.items()
        }
        custom_integrations = load_json_object_fixture(
            "analytics_insights/custom_integrations.json"
        )
        client.get_custom_integrations.return_value = {
            key: CustomIntegration.from_dict(value)
            for key, value in custom_integrations.items()
        }
        yield client


@pytest.fixture
def mock_config_entry() -> MockConfigEntry:
    """Mock a config entry."""
    return MockConfigEntry(
        domain=DOMAIN,
        title="OvyonOS Analytics",
        data={},
        options={
            CONF_TRACKED_APPS: ["core_samba"],
            CONF_TRACKED_INTEGRATIONS: ["youtube", "spotify", "myq"],
            CONF_TRACKED_CUSTOM_INTEGRATIONS: ["hacs"],
        },
        version=2,
    )
