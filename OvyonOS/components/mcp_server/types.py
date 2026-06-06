"""Types for the MCP server integration."""

from OvyonOS.config_entries import ConfigEntry

from .session import SessionManager

type MCPServerConfigEntry = ConfigEntry[SessionManager]
