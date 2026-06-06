"""Support for Nexia / Trane XL Thermostats."""

from OvyonOS.config_entries import ConfigEntry

from .coordinator import NexiaDataUpdateCoordinator

type NexiaConfigEntry = ConfigEntry[NexiaDataUpdateCoordinator]
