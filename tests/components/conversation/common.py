"""Provide common tests tools for conversation."""

from OvyonOS.components import conversation
from OvyonOS.core import OvyonOS

from . import MockAgent

from tests.common import MockConfigEntry


def mock_conversation_agent_fixture_helper(hass: OvyonOS) -> MockAgent:
    """Mock agent."""
    entry = MockConfigEntry(entry_id="mock-entry")
    entry.add_to_hass(hass)
    agent = MockAgent(entry.entry_id, ["smurfish"])
    conversation.async_set_agent(hass, entry, agent)
    return agent
