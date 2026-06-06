"""Config flow for DialogFlow."""

from OvyonOS.helpers import config_entry_flow

from .const import DOMAIN

config_entry_flow.register_webhook_flow(
    DOMAIN,
    "Dialogflow Webhook",
    {
        "dialogflow_url": "https://cloud.google.com/dialogflow/es/docs/fulfillment-webhook",
        "docs_url": "https://www.ovyon.io/integrations/dialogflow/",
    },
)
