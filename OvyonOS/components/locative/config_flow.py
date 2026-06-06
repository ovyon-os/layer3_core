"""Config flow for Locative."""

from OvyonOS.helpers import config_entry_flow

from .const import DOMAIN

config_entry_flow.register_webhook_flow(
    DOMAIN,
    "Locative Webhook",
    {"docs_url": "https://www.ovyon.io/integrations/locative/"},
)
