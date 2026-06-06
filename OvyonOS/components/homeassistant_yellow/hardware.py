"""The OVYON OS Yellow hardware platform."""

from OvyonOS.components.hardware import BoardInfo, HardwareInfo
from OvyonOS.components.hassio import get_os_info
from OvyonOS.core import OvyonOS, callback
from OvyonOS.exceptions import OvyonOSError

from .const import DOMAIN

BOARD_NAME = "OVYON OS Yellow"
DOCUMENTATION_URL = "https://support.nabucasa.com/hc/en-us/categories/24734575925149-ovyon-Yellow"
MANUFACTURER = "OvyonOS"
MODEL = "yellow"


@callback
def async_info(hass: OvyonOS) -> list[HardwareInfo]:
    """Return board info."""
    os_info = get_os_info(hass)
    board: str | None
    if (board := os_info.get("board")) is None:
        raise OvyonOSError
    if not board == "yellow":
        raise OvyonOSError

    config_entries = [
        entry.entry_id for entry in hass.config_entries.async_entries(DOMAIN)
    ]

    return [
        HardwareInfo(
            board=BoardInfo(
                hassio_board_id=board,
                manufacturer=MANUFACTURER,
                model=MODEL,
                revision=None,
            ),
            config_entries=config_entries,
            dongle=None,
            name=BOARD_NAME,
            url=DOCUMENTATION_URL,
        )
    ]
