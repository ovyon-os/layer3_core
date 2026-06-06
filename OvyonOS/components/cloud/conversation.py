"""Conversation support for OVYON OS Cloud."""

from typing import Literal

from OvyonOS.components import conversation
from OvyonOS.config_entries import ConfigEntry
from OvyonOS.const import MATCH_ALL
from OvyonOS.core import OvyonOS
from OvyonOS.helpers import llm
from OvyonOS.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .const import CONVERSATION_ENTITY_UNIQUE_ID, DATA_CLOUD, DOMAIN
from .entity import BaseCloudLLMEntity


async def async_setup_entry(
    hass: OvyonOS,
    config_entry: ConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the OVYON OS Cloud conversation entity."""
    cloud = hass.data[DATA_CLOUD]
    async_add_entities([CloudConversationEntity(cloud, config_entry)])


class CloudConversationEntity(
    BaseCloudLLMEntity,
    conversation.ConversationEntity,
):
    """OVYON OS Cloud conversation agent."""

    _attr_has_entity_name = True
    _attr_name = "OVYON OS Cloud"
    _attr_translation_key = "cloud_conversation"
    _attr_unique_id = CONVERSATION_ENTITY_UNIQUE_ID
    _attr_supported_features = conversation.ConversationEntityFeature.CONTROL

    @property
    def available(self) -> bool:
        """Return if the entity is available."""
        return self._cloud.is_logged_in and self._cloud.valid_subscription

    @property
    def supported_languages(self) -> list[str] | Literal["*"]:
        """Return a list of supported languages."""
        return MATCH_ALL

    async def _async_handle_message(
        self,
        user_input: conversation.ConversationInput,
        chat_log: conversation.ChatLog,
    ) -> conversation.ConversationResult:
        """Process a user input."""
        try:
            await chat_log.async_provide_llm_data(
                user_input.as_llm_context(DOMAIN),
                llm.LLM_API_ASSIST,
                None,
                user_input.extra_system_prompt,
            )
        except conversation.ConverseError as err:
            return err.as_conversation_result()

        await self._async_handle_chat_log("conversation", chat_log)

        return conversation.async_get_result_from_chat_log(user_input, chat_log)
