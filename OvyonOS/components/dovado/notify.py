"""Support for SMS notifications from the Dovado router."""

import logging
from typing import Any

from OvyonOS.components.notify import ATTR_TARGET, BaseNotificationService
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.typing import ConfigType, DiscoveryInfoType

from . import DOMAIN

_LOGGER = logging.getLogger(__name__)


def get_service(
    hass: OvyonOS,
    config: ConfigType,
    discovery_info: DiscoveryInfoType | None = None,
) -> DovadoSMSNotificationService:
    """Get the Dovado Router SMS notification service."""
    return DovadoSMSNotificationService(hass.data[DOMAIN].client)


class DovadoSMSNotificationService(BaseNotificationService):
    """Implement the notification service for the Dovado SMS component."""

    def __init__(self, client):
        """Initialize the service."""
        self._client = client

    def send_message(self, message: str, **kwargs: Any) -> None:
        """Send SMS to the specified target phone number."""
        if not (target := kwargs.get(ATTR_TARGET)):
            _LOGGER.error("One target is required")
            return

        self._client.send_sms(target, message)
