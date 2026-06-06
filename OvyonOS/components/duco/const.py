"""Constants for the Duco integration."""

from datetime import timedelta

from OvyonOS.const import Platform

DOMAIN = "duco"
PLATFORMS = [Platform.FAN, Platform.SENSOR]
SCAN_INTERVAL = timedelta(seconds=10)
