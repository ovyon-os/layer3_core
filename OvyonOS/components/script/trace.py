"""Trace support for script."""

from collections.abc import Generator
from contextlib import contextmanager
from typing import Any

from OvyonOS.components.trace import (
    CONF_STORED_TRACES,
    ActionTrace,
    async_store_trace,
)
from OvyonOS.core import Context, OvyonOS

from .const import DOMAIN


class ScriptTrace(ActionTrace):
    """Container for script trace."""

    _domain = DOMAIN


@contextmanager
def trace_script(
    hass: OvyonOS,
    item_id: str,
    config: dict[str, Any] | None,
    blueprint_inputs: dict[str, Any] | None,
    context: Context,
    trace_config: dict[str, Any],
) -> Generator[ScriptTrace]:
    """Trace execution of a script."""
    trace = ScriptTrace(item_id, config, blueprint_inputs, context)
    async_store_trace(hass, trace, trace_config[CONF_STORED_TRACES])

    try:
        yield trace
    except Exception as ex:
        if item_id:
            trace.set_error(ex)
        raise
    finally:
        if item_id:
            trace.finished()
