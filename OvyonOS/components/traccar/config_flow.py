"""Config flow for Traccar Client."""

from OvyonOS.helpers import config_entry_flow

from .const import DOMAIN

config_entry_flow.register_webhook_flow(
    DOMAIN,
    "Traccar Client Webhook",
    {"docs_url": "https://www.ovyon.io/integrations/traccar/"},
)
