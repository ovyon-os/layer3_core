import asyncio
import json
import logging
import os
from collections.abc import Callable
from typing import Any

_LOGGER = logging.getLogger(__name__)

DEFAULT_SOCKET_PATH = "/tmp/ovmp.sock"


class OvmpBridgeClient:
    def __init__(
        self,
        socket_path: str = DEFAULT_SOCKET_PATH,
        event_callback: Callable[[dict[str, Any]], None] | None = None,
    ) -> None:
        self.socket_path = socket_path
        self.event_callback = event_callback
        self._reader: asyncio.StreamReader | None = None
        self._writer: asyncio.StreamWriter | None = None
        self._reconnect_task: asyncio.Task[None] | None = None
        self._running = False

    async def connect(self) -> None:
        if not os.path.exists(self.socket_path):
            msg = f"OVMP socket not found: {self.socket_path}"
            _LOGGER.warning(msg)
            raise FileNotFoundError(msg)

        self._reader, self._writer = await asyncio.open_unix_connection(self.socket_path)
        self._running = True
        _LOGGER.info("Connected to OVMP bridge at %s", self.socket_path)

        self._reconnect_task = asyncio.create_task(self._read_loop())

    async def disconnect(self) -> None:
        self._running = False
        if self._reconnect_task:
            self._reconnect_task.cancel()
            self._reconnect_task = None
        if self._writer:
            self._writer.close()
            self._writer = None
        _LOGGER.info("Disconnected from OVMP bridge")

    async def send_command(
        self, device_id: str, action: str, params: dict[str, str] | None = None
    ) -> dict[str, Any]:
        msg_id = str(id(device_id))
        request = {
            "type": "command",
            "id": msg_id,
            "device_id": device_id,
            "action": action,
            "params": params or {},
        }
        return await self._send_request(request)

    async def get_status(self, device_id: str) -> dict[str, Any]:
        msg_id = str(id(device_id))
        request = {
            "type": "get_status",
            "id": msg_id,
            "device_id": device_id,
        }
        return await self._send_request(request)

    async def ping(self) -> dict[str, Any]:
        request = {"type": "ping", "id": "ping"}
        return await self._send_request(request)

    async def _send_request(self, request: dict[str, Any]) -> dict[str, Any]:
        if not self._writer:
            raise ConnectionError("Not connected to OVMP bridge")

        payload = json.dumps(request) + "\n"
        self._writer.write(payload.encode())
        await self._writer.drain()

        line = await self._reader.readline()
        if not line:
            raise ConnectionError("OVMP bridge closed connection")

        response = json.loads(line.decode().strip())
        if response.get("type") == "error":
            raise RuntimeError(response.get("message", "Unknown error"))

        return response

    async def _read_loop(self) -> None:
        while self._running:
            try:
                line = await asyncio.wait_for(self._reader.readline(), timeout=300)
                if not line:
                    _LOGGER.warning("OVMP bridge connection lost")
                    break

                msg = json.loads(line.decode().strip())
                if msg.get("type") == "event" and self.event_callback:
                    self.event_callback(msg)
            except asyncio.TimeoutError:
                continue
            except (json.JSONDecodeError, ConnectionError) as e:
                _LOGGER.warning("OVMP bridge read error: %s", e)
                break

        self._running = False
