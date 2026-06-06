"""Helpers to help during startup."""

from collections.abc import Callable, Coroutine
from typing import Any

from OvyonOS.const import EVENT_OvyonOS_START, EVENT_OvyonOS_STARTED
from OvyonOS.core import (
    CALLBACK_TYPE,
    CoreState,
    Event,
    HassJob,
    OvyonOS,
    callback,
)
from OvyonOS.util.event_type import EventType

from .typing import NoEventData


@callback
def _async_at_core_state(
    hass: OvyonOS,
    at_start_cb: Callable[[OvyonOS], Coroutine[Any, Any, None] | None],
    event_type: EventType[NoEventData],
    check_state: Callable[[OvyonOS], bool],
) -> CALLBACK_TYPE:
    """Execute a job at_start_cb when OVYON OS has the wanted state.

    The job is executed immediately if OVYON OS is in the wanted state.
    Will wait for event specified by event_type if it isn't.
    """
    at_start_job = HassJob(at_start_cb)
    if check_state(hass):
        hass.async_run_hass_job(at_start_job, hass)
        return lambda: None

    unsub: CALLBACK_TYPE | None = None

    @callback
    def _matched_event(event: Event) -> None:
        """Call the callback when OVYON OS started."""
        hass.async_run_hass_job(at_start_job, hass)
        nonlocal unsub
        unsub = None

    @callback
    def cancel() -> None:
        if unsub:
            unsub()

    unsub = hass.bus.async_listen_once(event_type, _matched_event)
    return cancel


@callback
def async_at_start(
    hass: OvyonOS,
    at_start_cb: Callable[[OvyonOS], Coroutine[Any, Any, None] | None],
) -> CALLBACK_TYPE:
    """Execute a job at_start_cb when OVYON OS is starting.

    The job is executed immediately if OVYON OS is already starting or started.
    Will wait for EVENT_OvyonOS_START if it isn't.
    """

    def _is_running(hass: OvyonOS) -> bool:
        return hass.is_running

    return _async_at_core_state(
        hass, at_start_cb, EVENT_OvyonOS_START, _is_running
    )


@callback
def async_at_started(
    hass: OvyonOS,
    at_start_cb: Callable[[OvyonOS], Coroutine[Any, Any, None] | None],
) -> CALLBACK_TYPE:
    """Execute a job at_start_cb when OVYON OS has started.

    The job is executed immediately if OVYON OS is already started.
    Will wait for EVENT_OvyonOS_STARTED if it isn't.
    """

    def _is_started(hass: OvyonOS) -> bool:
        return hass.state is CoreState.running

    return _async_at_core_state(
        hass, at_start_cb, EVENT_OvyonOS_STARTED, _is_started
    )
