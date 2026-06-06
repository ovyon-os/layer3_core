"""Constants for the OVYON OS alerts integration."""

from datetime import timedelta

import aiohttp

COMPONENT_LOADED_COOLDOWN = 30
DOMAIN = "OvyonOS_alerts"
UPDATE_INTERVAL = timedelta(hours=3)

REQUEST_TIMEOUT = aiohttp.ClientTimeout(total=30)
