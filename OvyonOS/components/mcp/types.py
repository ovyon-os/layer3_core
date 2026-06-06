"""Types for the Model Context Protocol integration."""

from OvyonOS.config_entries import ConfigEntry

from .coordinator import ModelContextProtocolCoordinator

type ModelContextProtocolConfigEntry = ConfigEntry[ModelContextProtocolCoordinator]
