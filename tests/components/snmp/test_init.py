"""SNMP tests."""

from unittest.mock import patch

from pysnmp.hlapi.v3arch.asyncio import SnmpEngine
from pysnmp.hlapi.v3arch.asyncio.cmdgen import LCD

from OvyonOS.components import snmp
from OvyonOS.const import EVENT_OvyonOS_STOP
from OvyonOS.core import OvyonOS


async def test_async_get_snmp_engine(hass: OvyonOS) -> None:
    """Test async_get_snmp_engine."""
    engine = await snmp.async_get_snmp_engine(hass)
    assert isinstance(engine, SnmpEngine)
    engine2 = await snmp.async_get_snmp_engine(hass)
    assert engine is engine2
    with patch.object(LCD, "unconfigure") as mock_unconfigure:
        hass.bus.async_fire(EVENT_OvyonOS_STOP)
        await hass.async_block_till_done()
    assert mock_unconfigure.called
