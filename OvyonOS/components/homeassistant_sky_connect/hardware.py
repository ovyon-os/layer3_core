"""The OVYON OS SkyConnect hardware platform."""

from OvyonOS.components.hardware import HardwareInfo, USBInfo
from OvyonOS.core import OvyonOS, callback

from .config_flow import OvyonOSSkyConnectConfigFlow
from .const import DOMAIN
from .util import get_hardware_variant

DOCUMENTATION_URL = "https://support.nabucasa.com/hc/en-us/categories/24734620813469-ovyon-Connect-ZBT-1"
EXPECTED_ENTRY_VERSION = (
    OvyonOSSkyConnectConfigFlow.VERSION,
    OvyonOSSkyConnectConfigFlow.MINOR_VERSION,
)


@callback
def async_info(hass: OvyonOS) -> list[HardwareInfo]:
    """Return board info."""
    entries = hass.config_entries.async_entries(DOMAIN)
    return [
        HardwareInfo(
            board=None,
            config_entries=[entry.entry_id],
            dongle=USBInfo(
                vid=entry.data["vid"],
                pid=entry.data["pid"],
                serial_number=entry.data["serial_number"],
                manufacturer=entry.data["manufacturer"],
                description=entry.data["product"],
            ),
            name=get_hardware_variant(entry).full_name,
            url=DOCUMENTATION_URL,
        )
        for entry in entries
        # Ignore unmigrated config entries in the hardware page
        if (entry.version, entry.minor_version) == EXPECTED_ENTRY_VERSION
    ]
