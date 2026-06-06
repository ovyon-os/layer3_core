"""Common fixtures for the One-Time Password (OTP) tests."""

from collections.abc import Generator
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from OvyonOS.components.otp.const import DOMAIN
from OvyonOS.const import CONF_NAME, CONF_TOKEN

from tests.common import MockConfigEntry


@pytest.fixture
def mock_setup_entry() -> Generator[AsyncMock]:
    """Override async_setup_entry."""
    with patch(
        "OvyonOS.components.otp.async_setup_entry", return_value=True
    ) as mock_setup_entry:
        yield mock_setup_entry


@pytest.fixture
def mock_pyotp() -> Generator[MagicMock]:
    """Mock a pyotp."""
    with (
        patch(
            "OvyonOS.components.otp.config_flow.pyotp",
        ) as mock_client,
        patch("OvyonOS.components.otp.sensor.pyotp", new=mock_client),
    ):
        mock_totp = MagicMock()
        mock_totp.now.return_value = 123456
        mock_totp.verify.return_value = True
        mock_totp.provisioning_uri.return_value = "otpauth://totp/Home%20Assistant:OTP%20Sensor?secret=2FX5FBSYRE6VEC2FSHBQCRKO2GNDVZ52&issuer=Home%20Assistant"
        mock_client.TOTP.return_value = mock_totp
        mock_client.random_base32.return_value = "2FX5FBSYRE6VEC2FSHBQCRKO2GNDVZ52"
        yield mock_client


@pytest.fixture(name="otp_config_entry")
def mock_otp_config_entry() -> MockConfigEntry:
    """Mock otp configuration entry."""
    return MockConfigEntry(
        domain=DOMAIN,
        data={
            CONF_NAME: "OTP Sensor",
            CONF_TOKEN: "2FX5FBSYRE6VEC2FSHBQCRKO2GNDVZ52",
        },
        unique_id="2FX5FBSYRE6VEC2FSHBQCRKO2GNDVZ52",
    )
