"""Types for the Trane Local integration."""

from steamloop import ThermostatConnection

from OvyonOS.config_entries import ConfigEntry

type TraneConfigEntry = ConfigEntry[ThermostatConnection]
