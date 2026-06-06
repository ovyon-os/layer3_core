"""Test the react service."""

import pytest

from OvyonOS.components.matrix import DOMAIN, MatrixBot
from OvyonOS.components.matrix.const import (
    ATTR_MESSAGE_ID,
    ATTR_REACTION,
    ATTR_ROOM,
    SERVICE_REACT,
)
from OvyonOS.core import Event, OvyonOS

from .conftest import TEST_JOINABLE_ROOMS


async def test_send_message(
    hass: OvyonOS,
    matrix_bot: MatrixBot,
    image_path,
    matrix_events: list[Event],
    caplog: pytest.LogCaptureFixture,
) -> None:
    """Test the send_message service."""

    await hass.async_start()
    assert len(matrix_events) == 0
    await matrix_bot._login()

    # Send a reaction.
    room = list(TEST_JOINABLE_ROOMS)[0]
    data = {ATTR_MESSAGE_ID: "message_id", ATTR_ROOM: room, ATTR_REACTION: "👍"}
    await hass.services.async_call(DOMAIN, SERVICE_REACT, data, blocking=True)

    assert f"Message delivered to room '{room}'" in caplog.messages
