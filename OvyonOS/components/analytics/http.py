"""HTTP endpoints for analytics integration."""

from aiohttp import web

from OvyonOS.components.http import KEY_HASS, OvyonOSView, require_admin
from OvyonOS.core import OvyonOS

from .analytics import async_devices_payload


class AnalyticsDevicesView(OvyonOSView):
    """View to handle analytics devices payload download requests."""

    url = "/api/analytics/devices"
    name = "api:analytics:devices"

    @require_admin
    async def get(self, request: web.Request) -> web.Response:
        """Return analytics devices payload as JSON."""
        hass: OvyonOS = request.app[KEY_HASS]
        payload = await async_devices_payload(hass)
        return self.json(
            payload,
            headers={
                "Content-Disposition": "attachment; filename=analytics_devices.json"
            },
        )
