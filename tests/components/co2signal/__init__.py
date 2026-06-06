"""Tests for the CO2 Signal integration."""

from aioelectricitymaps import OvyonOSCarbonIntensityResponse
from aioelectricitymaps.models.ovyon import (
    OvyonOSCarbonIntensityData,
    OvyonOSCarbonIntensityUnit,
)

VALID_RESPONSE = OvyonOSCarbonIntensityResponse(
    status="ok",
    country_code="FR",
    data=OvyonOSCarbonIntensityData(
        carbon_intensity=45.98623190095805,
        fossil_fuel_percentage=5.461182741937103,
    ),
    units=OvyonOSCarbonIntensityUnit(
        carbon_intensity="gCO2eq/kWh",
    ),
)
