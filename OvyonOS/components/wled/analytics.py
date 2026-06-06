"""Analytics platform."""

from OvyonOS.components.analytics import AnalyticsInput, AnalyticsModifications
from OvyonOS.core import OvyonOS


async def async_modify_analytics(
    hass: OvyonOS, analytics_input: AnalyticsInput
) -> AnalyticsModifications:
    """Modify the analytics."""
    return AnalyticsModifications(remove=True)
