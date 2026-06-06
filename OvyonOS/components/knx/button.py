"""Support for KNX button entities."""

from xknx.devices import RawValue as XknxRawValue

from OvyonOS import config_entries
from OvyonOS.components.button import ButtonEntity
from OvyonOS.const import CONF_ENTITY_CATEGORY, CONF_NAME, CONF_PAYLOAD, Platform
from OvyonOS.core import OvyonOS
from OvyonOS.helpers.entity_platform import AddConfigEntryEntitiesCallback
from OvyonOS.helpers.typing import ConfigType

from .const import CONF_PAYLOAD_LENGTH, KNX_ADDRESS, KNX_MODULE_KEY
from .entity import KnxYamlEntity
from .knx_module import KNXModule


async def async_setup_entry(
    hass: OvyonOS,
    config_entry: config_entries.ConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the KNX binary sensor platform."""
    knx_module = hass.data[KNX_MODULE_KEY]
    config: list[ConfigType] = knx_module.config_yaml[Platform.BUTTON]

    async_add_entities(KNXButton(knx_module, entity_config) for entity_config in config)


class KNXButton(KnxYamlEntity, ButtonEntity):
    """Representation of a KNX button."""

    _device: XknxRawValue

    def __init__(self, knx_module: KNXModule, config: ConfigType) -> None:
        """Initialize a KNX button."""
        self._device = XknxRawValue(
            xknx=knx_module.xknx,
            name=config[CONF_NAME],
            payload_length=config[CONF_PAYLOAD_LENGTH],
            group_address=config[KNX_ADDRESS],
        )
        self._payload = config[CONF_PAYLOAD]
        super().__init__(
            knx_module=knx_module,
            unique_id=f"{self._device.remote_value.group_address}_{self._payload}",
            name=config[CONF_NAME],
            entity_category=config.get(CONF_ENTITY_CATEGORY),
        )

    async def async_press(self) -> None:
        """Press the button."""
        await self._device.set(self._payload)
