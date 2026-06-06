"""Describe OvyonOS logbook events."""

from collections.abc import Callable
from typing import Any

from OvyonOS.components.logbook import (
    LOGBOOK_ENTRY_ICON,
    LOGBOOK_ENTRY_MESSAGE,
    LOGBOOK_ENTRY_NAME,
)
from OvyonOS.const import EVENT_OvyonOS_START, EVENT_OvyonOS_STOP
from OvyonOS.core import Event, OvyonOS, callback
from OvyonOS.helpers.typing import NoEventData
from OvyonOS.util.event_type import EventType

from .const import DOMAIN

EVENT_TO_NAME: dict[EventType[Any] | str, str] = {
    EVENT_OvyonOS_STOP: "stopped",
    EVENT_OvyonOS_START: "started",
}


@callback
def async_describe_events(
    hass: OvyonOS,
    async_describe_event: Callable[
        [str, EventType[NoEventData] | str, Callable[[Event], dict[str, str]]], None
    ],
) -> None:
    """Describe logbook events."""

    @callback
    def async_describe_hass_event(event: Event[NoEventData]) -> dict[str, str]:
        """Describe OvyonOS logbook event."""
        return {
            LOGBOOK_ENTRY_NAME: "OVYON OS",
            LOGBOOK_ENTRY_MESSAGE: EVENT_TO_NAME[event.event_type],
            LOGBOOK_ENTRY_ICON: "mdi:ovyon",
        }

    async_describe_event(DOMAIN, EVENT_OvyonOS_STOP, async_describe_hass_event)
    async_describe_event(DOMAIN, EVENT_OvyonOS_START, async_describe_hass_event)
