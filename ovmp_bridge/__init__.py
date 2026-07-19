"""OVMP bridge — Python client for the OVMP Rust daemon.

This is the Core side of Bridge 1 (INTEGRATION.md). It talks to the OVMP daemon's
UNIX socket (see layer_2_network_ovmp/ovmp/src/bridge.rs, DEFAULT_SOCKET_PATH
= /tmp/ovmp.sock) using newline-delimited JSON, matching BridgeRequest /
BridgeResponse in the Rust side.

Usage:
    from ovmp_bridge import OvmpBridge
    bridge = OvmpBridge()
    await bridge.connect()
    await bridge.send_command("socket_01", "turn_on", {})
    status = await bridge.get_status("socket_01")
"""

from __future__ import annotations

import asyncio
import json
import logging
import uuid
from typing import Any

_LOGGER = logging.getLogger(__name__)

DEFAULT_SOCKET_PATH = "/tmp/ovmp.sock"


class OvmpError(Exception):
    """Raised when an OVMP bridge operation fails."""


class OvmpBridge:
    """Async JSON-over-UNIX-socket client for the OVMP daemon."""

    def __init__(self, socket_path: str = DEFAULT_SOCKET_PATH) -> None:
        self.socket_path = socket_path
        self._reader: asyncio.StreamReader | None = None
        self._writer: asyncio.StreamWriter | None = None
        self._lock = asyncio.Lock()

    async def connect(self) -> None:
        try:
            self._reader, self._writer = await asyncio.open_unix_connection(self.socket_path)
            _LOGGER.info("Connected to OVMP daemon at %s", self.socket_path)
        except (OSError, asyncio.TimeoutError) as err:
            raise OvmpError(f"Cannot connect to OVMP daemon: {err}") from err

    async def close(self) -> None:
        if self._writer:
            self._writer.close()
            try:
                await self._writer.wait_closed()
            except OSError:
                pass
            self._writer = None
            self._reader = None

    @property
    def connected(self) -> bool:
        return self._writer is not None and not self._writer.is_closing()

    async def _request(self, payload: dict[str, Any]) -> dict[str, Any]:
        if not self.connected:
            await self.connect()
        assert self._writer is not None and self._reader is not None

        async with self._lock:
            line = json.dumps(payload) + "\n"
            self._writer.write(line.encode("utf-8"))
            await self._writer.drain()

            raw = await asyncio.wait_for(self._reader.readline(), timeout=10)
            if not raw:
                raise OvmpError("OVMP daemon closed the connection")
            return json.loads(raw.decode("utf-8"))

    async def send_command(
        self, device_id: str, action: str, params: dict[str, str] | None = None
    ) -> dict[str, Any]:
        request = {
            "type": "command",
            "id": uuid.uuid4().hex,
            "device_id": device_id,
            "action": action,
            "params": params or {},
        }
        response = await self._request(request)
        if response.get("type") == "error":
            raise OvmpError(response.get("message", "unknown error"))
        return response.get("data", {})

    async def get_status(self, device_id: str) -> dict[str, Any]:
        request = {
            "type": "get_status",
            "id": uuid.uuid4().hex,
            "device_id": device_id,
        }
        response = await self._request(request)
        if response.get("type") == "error":
            raise OvmpError(response.get("message", "unknown error"))
        return response.get("data", {})

    async def ping(self) -> bool:
        request = {"type": "ping", "id": uuid.uuid4().hex}
        try:
            response = await self._request(request)
            return response.get("type") == "ok"
        except (OvmpError, asyncio.TimeoutError):
            return False
