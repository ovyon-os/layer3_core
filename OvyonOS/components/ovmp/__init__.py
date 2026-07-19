"""OVMP integration for OVYON Core.

Wires Core service calls to physical devices through the OVMP daemon.
When a service like light.turn_on is called, this component forwards the
command to the OVMP daemon (Rust) over the UNIX socket, which delivers it
to the target ESP32 device over QUIC.

This closes Bridge 1: Core automation → OVMP → real device.
"""

from __future__ import annotations

import logging
from typing import Any

from OvyonOS.core import OvyonOS, ServiceCall
from OvyonOS.helpers.typing import ConfigType

from ovmp_bridge import OvmpBridge, OvmpError

_LOGGER = logging.getLogger(__name__)

DOMAIN = "ovmp"

# Map Core (domain, service) → OVMP device action
SERVICE_ACTION_MAP: dict[tuple[str, str], str] = {
    ("light", "turn_on"): "turn_on",
    ("light", "turn_off"): "turn_off",
    ("switch", "turn_on"): "turn_on",
    ("switch", "turn_off"): "turn_off",
    ("lock", "lock"): "lock",
    ("lock", "unlock"): "unlock",
}


async def async_setup(hass: OvyonOS, config: ConfigType) -> bool:
    conf = config.get(DOMAIN, {})
    socket_path = conf.get("socket_path", "/tmp/ovmp.sock")

    bridge = OvmpBridge(socket_path)
    hass.data[DOMAIN] = bridge

    try:
        await bridge.connect()
    except OvmpError as err:
        _LOGGER.warning("OVMP daemon not available yet: %s (will retry on demand)", err)

    async def handle_send(call: ServiceCall) -> None:
        device_id = call.data["device_id"]
        action = call.data["action"]
        params = call.data.get("params", {})
        try:
            result = await bridge.send_command(device_id, action, params)
            _LOGGER.info("OVMP command ok: %s.%s → %s", device_id, action, result)
        except OvmpError as err:
            _LOGGER.error("OVMP command failed: %s", err)

    hass.services.async_register(DOMAIN, "send_command", handle_send)

    # Intercept common device services and forward to OVMP
    async def forward_service(call: ServiceCall) -> None:
        entity_id = call.data.get("entity_id")
        if not entity_id:
            return
        device_id = str(entity_id).split(".", 1)[-1]
        action = SERVICE_ACTION_MAP.get((call.domain, call.service))
        if action is None:
            return
        try:
            await bridge.send_command(device_id, action, {})
        except OvmpError as err:
            _LOGGER.error("OVMP forward failed for %s: %s", entity_id, err)

    for (domain, service) in SERVICE_ACTION_MAP:
        hass.services.async_register(f"{DOMAIN}_{domain}", service, forward_service)

    _LOGGER.info("OVMP integration ready (socket=%s)", socket_path)
    return True
