"""AION webhook — receives NLU intents from the AION server and executes them.

This is the Core side of Bridge 2 (INTEGRATION.md). The AION server (port 9876)
does STT + NLU, then POSTs the resolved intent here. This handler translates the
intent into an OVYON Core service call, which in turn drives devices (via OVMP).

Endpoint registered: POST /api/aion/intent
"""

from __future__ import annotations

import logging
from typing import Any

from aiohttp import web

from OvyonOS.components.http import OvyonOSView
from OvyonOS.core import OvyonOS

_LOGGER = logging.getLogger(__name__)

DOMAIN = "aion_webhook"


async def async_setup(hass: OvyonOS, config: Any) -> bool:
    hass.http.register_view(AionIntentView(hass))
    _LOGGER.info("AION intent webhook registered at /api/aion/intent")
    return True


class AionIntentView(OvyonOSView):
    url = "/api/aion/intent"
    name = "api:aion:intent"
    requires_auth = False  # local-only service; secured at network layer

    def __init__(self, hass: OvyonOS) -> None:
        self.hass = hass

    async def post(self, request: web.Request) -> web.Response:
        try:
            data = await request.json()
        except ValueError:
            return self.json({"error": "invalid_json"}, status_code=400)

        intent = data.get("intent")
        domain = data.get("domain")
        service = data.get("service")
        entity_id = data.get("entity_id")
        room = data.get("room")

        _LOGGER.info("AION intent received: %s (%s.%s) entity=%s room=%s",
                     intent, domain, service, entity_id, room)

        if not domain or not service:
            return self.json({"executed": False, "reason": "missing_service"}, status_code=400)

        service_data: dict[str, Any] = {}
        if entity_id:
            service_data["entity_id"] = entity_id

        try:
            await self.hass.services.async_call(
                domain, service, service_data, blocking=True
            )
            return self.json({
                "executed": True,
                "intent": intent,
                "domain": domain,
                "service": service,
                "entity_id": entity_id,
            })
        except Exception as err:  # noqa: BLE001 — report any service failure to caller
            _LOGGER.error("AION intent execution failed: %s", err)
            return self.json({"executed": False, "reason": str(err)}, status_code=500)
