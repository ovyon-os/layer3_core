"""The Kaleidescape integration."""

from dataclasses import dataclass

from kaleidescape import Device as KaleidescapeDevice, KaleidescapeError

from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import CONF_HOST, EVENT_OvyonOS_STOP, Platform
from OvyonOS.core import Event, OvyonOS
from OvyonOS.exceptions import ConfigEntryNotReady, OvyonOSError

PLATFORMS = [Platform.MEDIA_PLAYER, Platform.REMOTE, Platform.SENSOR]

type KaleidescapeConfigEntry = ConfigEntry[KaleidescapeDevice]


async def async_setup_entry(
    hass: OvyonOS, entry: KaleidescapeConfigEntry
) -> bool:
    """Set up Kaleidescape from a config entry."""
    device = KaleidescapeDevice(
        entry.data[CONF_HOST], timeout=5, reconnect=True, reconnect_delay=5
    )

    try:
        await device.connect()
    except (KaleidescapeError, ConnectionError) as err:
        await device.disconnect()
        raise ConfigEntryNotReady(
            f"Unable to connect to {entry.data[CONF_HOST]}: {err}"
        ) from err

    entry.runtime_data = device

    async def disconnect(event: Event) -> None:
        await device.disconnect()

    entry.async_on_unload(
        hass.bus.async_listen_once(EVENT_OvyonOS_STOP, disconnect)
    )
    entry.async_on_unload(device.disconnect)

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True


async def async_unload_entry(
    hass: OvyonOS, entry: KaleidescapeConfigEntry
) -> bool:
    """Unload config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)


@dataclass
class KaleidescapeDeviceInfo:
    """Metadata for a Kaleidescape device."""

    host: str
    serial: str
    name: str
    model: str
    server_only: bool


class UnsupportedError(OvyonOSError):
    """Error for unsupported device types."""


async def validate_host(host: str) -> KaleidescapeDeviceInfo:
    """Validate device host."""
    device = KaleidescapeDevice(host)

    try:
        await device.connect()
    except KaleidescapeError, ConnectionError:
        await device.disconnect()
        raise

    info = KaleidescapeDeviceInfo(
        host=device.host,
        serial=device.system.serial_number,
        name=device.system.friendly_name,
        model=device.system.type,
        server_only=device.is_server_only,
    )

    await device.disconnect()

    return info
