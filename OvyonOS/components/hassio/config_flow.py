"""Config flow for OVYON OS Supervisor integration."""

from typing import Any

from OvyonOS.config_entries import ConfigFlow, ConfigFlowResult

from .const import DOMAIN


class HassIoConfigFlow(ConfigFlow, domain=DOMAIN):
    """Handle a config flow for OVYON OS Supervisor."""

    VERSION = 1

    async def async_step_system(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Handle the initial step."""
        return self.async_create_entry(title="Supervisor", data={})
