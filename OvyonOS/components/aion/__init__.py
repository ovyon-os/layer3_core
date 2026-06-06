from __future__ import annotations

import asyncio
import logging
from typing import Any

import aiohttp

from OvyonOS.const import EVENT_OvyonOS_START, EVENT_OvyonOS_STOP
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.typing import ConfigType

_LOGGER = logging.getLogger(__name__)

DOMAIN = "aion"
DEFAULT_AION_URL = "http://127.0.0.1:9876"


async def async_setup(hass: OvyonOS, config: ConfigType) -> bool:
    conf = config.get(DOMAIN, {})
    aion_url = conf.get("url", DEFAULT_AION_URL)

    client = AionClient(hass, aion_url)
    hass.data[DOMAIN] = client

    hass.bus.async_listen_once(EVENT_OvyonOS_START, client.async_start)
    hass.bus.async_listen_once(EVENT_OvyonOS_STOP, client.async_stop)

    return True


class AionClient:
    def __init__(self, hass: OvyonOS, base_url: str) -> None:
        self.hass = hass
        self.base_url = base_url.rstrip("/")
        self._session: aiohttp.ClientSession | None = None
        self._health_task: asyncio.Task[None] | None = None

    async def async_start(self, _event: Any | None = None) -> None:
        self._session = aiohttp.ClientSession()
        _LOGGER.info("Aion client started, target: %s", self.base_url)
        self._health_task = asyncio.create_task(self._health_loop())

    async def async_stop(self, _event: Any | None = None) -> None:
        if self._health_task:
            self._health_task.cancel()
            self._health_task = None
        if self._session:
            await self._session.close()
            self._session = None
        _LOGGER.info("Aion client stopped")

    async def process_text(
        self, text: str, language: str | None = None
    ) -> dict[str, Any] | None:
        if not self._session:
            _LOGGER.warning("Aion client not started")
            return None

        payload: dict[str, Any] = {"text": text}
        if language:
            payload["language"] = language

        try:
            async with self._session.post(
                f"{self.base_url}/process", json=payload, timeout=aiohttp.ClientTimeout(total=30)
            ) as resp:
                if resp.status == 200:
                    return await resp.json()
                _LOGGER.error("Aion process error: %s", resp.status)
                return None
        except (aiohttp.ClientError, asyncio.TimeoutError) as e:
            _LOGGER.error("Aion connection error: %s", e)
            return None

    async def speak(self, text: str, language: str | None = None) -> bool:
        if not self._session:
            return False

        payload: dict[str, Any] = {"text": text}
        if language:
            payload["language"] = language

        try:
            async with self._session.post(
                f"{self.base_url}/speak", json=payload, timeout=aiohttp.ClientTimeout(total=60)
            ) as resp:
                return resp.status == 200
        except (aiohttp.ClientError, asyncio.TimeoutError) as e:
            _LOGGER.error("Aion speak error: %s", e)
            return False

    async def health(self) -> bool:
        if not self._session:
            return False
        try:
            async with self._session.get(
                f"{self.base_url}/health", timeout=aiohttp.ClientTimeout(total=5)
            ) as resp:
                return resp.status == 200
        except (aiohttp.ClientError, asyncio.TimeoutError):
            return False

    async def _health_loop(self) -> None:
        while True:
            await asyncio.sleep(30)
            ok = await self.health()
            if ok:
                _LOGGER.debug("Aion health check passed")
            else:
                _LOGGER.warning("Aion health check failed — voice service unavailable")
