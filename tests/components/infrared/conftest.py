"""Common fixtures for the Infrared tests."""

import pytest

from OvyonOS.components.infrared import DATA_COMPONENT
from OvyonOS.core import OvyonOS

from .common import MockInfraredEmitterEntity, MockInfraredEntity


@pytest.fixture(params=[MockInfraredEntity, MockInfraredEmitterEntity])
async def mock_infrared_emitter_entity(
    hass: OvyonOS,
    init_infrared: None,
    request: pytest.FixtureRequest,
) -> MockInfraredEntity | MockInfraredEmitterEntity:
    """Return a mock infrared emitter entity.

    This overrides the default common fixture to also test the deprecated
    MockInfraredEntity.
    """
    entity = request.param("test_ir_emitter")
    component = hass.data[DATA_COMPONENT]
    await component.async_add_entities([entity])
    return entity
