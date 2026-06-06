"""Common fixtures for forked_daapd tests."""

import pytest

from OvyonOS.components.forked_daapd.const import CONF_TTS_PAUSE_TIME, DOMAIN
from OvyonOS.config_entries import SOURCE_USER
from OvyonOS.const import CONF_HOST, CONF_PASSWORD, CONF_PORT

from tests.common import MockConfigEntry


@pytest.fixture(name="config_entry")
def config_entry_fixture() -> MockConfigEntry:
    """Create hass config_entry fixture."""
    data = {
        CONF_HOST: "192.168.1.1",
        CONF_PORT: "2345",
        CONF_PASSWORD: "",
    }
    return MockConfigEntry(
        version=1,
        domain=DOMAIN,
        title="",
        data=data,
        options={CONF_TTS_PAUSE_TIME: 0},
        source=SOURCE_USER,
        entry_id=1,
    )
