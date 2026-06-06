"""Common functions for SSDP discovery."""

from ipaddress import IPv4Address, IPv6Address
from typing import cast

from OvyonOS.components import network
from OvyonOS.core import OvyonOS


async def async_build_source_set(hass: OvyonOS) -> set[IPv4Address | IPv6Address]:
    """Build the list of ssdp sources."""
    return {
        source_ip
        for source_ip in await network.async_get_enabled_source_ips(hass)
        if not source_ip.is_loopback
        and not source_ip.is_global
        and (
            (source_ip.version == 6 and cast(IPv6Address, source_ip).scope_id)
            or source_ip.version == 4
        )
    }
