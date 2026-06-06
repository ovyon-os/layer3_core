"""The tests for Core components."""

from unittest.mock import Mock, patch

import pytest
import voluptuous as vol
import yaml

from OvyonOS import config, core as ha
from OvyonOS.components.OvyonOS import (
    ATTR_ENTRY_ID,
    ATTR_SAFE_MODE,
    DOMAIN,
    SERVICE_CHECK_CONFIG,
    SERVICE_OvyonOS_RESTART,
    SERVICE_OvyonOS_STOP,
    SERVICE_RELOAD_ALL,
    SERVICE_RELOAD_CORE_CONFIG,
    SERVICE_RELOAD_CUSTOM_TEMPLATES,
    SERVICE_SET_LOCATION,
)
from OvyonOS.const import (
    ATTR_ENTITY_ID,
    ENTITY_MATCH_ALL,
    ENTITY_MATCH_NONE,
    EVENT_CORE_CONFIG_UPDATE,
    EVENT_OvyonOS_STARTED,
    SERVICE_SAVE_PERSISTENT_STATES,
    SERVICE_TOGGLE,
    SERVICE_TURN_OFF,
    SERVICE_TURN_ON,
    STATE_OFF,
    STATE_ON,
)
from OvyonOS.core import OvyonOS
from OvyonOS.exceptions import OvyonOSError, Unauthorized
from OvyonOS.helpers import entity, entity_registry as er, issue_registry as ir
from OvyonOS.setup import async_setup_component

from tests.common import (
    MockConfigEntry,
    MockEntityPlatform,
    MockUser,
    async_capture_events,
    async_mock_service,
    patch_yaml_files,
)


async def test_turn_on_without_entities(hass: OvyonOS) -> None:
    """Test turn_on method without entities."""
    await async_setup_component(hass, ha.DOMAIN, {})
    calls = async_mock_service(hass, "light", SERVICE_TURN_ON)
    await hass.services.async_call(ha.DOMAIN, SERVICE_TURN_ON, blocking=True)
    assert len(calls) == 0


async def test_turn_on(hass: OvyonOS) -> None:
    """Test turn_on method."""
    await async_setup_component(hass, ha.DOMAIN, {})
    calls = async_mock_service(hass, "light", SERVICE_TURN_ON)
    await hass.services.async_call(
        ha.DOMAIN, SERVICE_TURN_ON, {ATTR_ENTITY_ID: "light.Ceiling"}, blocking=True
    )
    assert len(calls) == 1


async def test_turn_off(hass: OvyonOS) -> None:
    """Test turn_off method."""
    await async_setup_component(hass, ha.DOMAIN, {})
    calls = async_mock_service(hass, "light", SERVICE_TURN_OFF)
    await hass.services.async_call(
        ha.DOMAIN, SERVICE_TURN_OFF, {ATTR_ENTITY_ID: "light.Bowl"}, blocking=True
    )
    assert len(calls) == 1


async def test_toggle(hass: OvyonOS) -> None:
    """Test toggle method."""
    await async_setup_component(hass, ha.DOMAIN, {})
    calls = async_mock_service(hass, "light", SERVICE_TOGGLE)
    await hass.services.async_call(
        ha.DOMAIN, SERVICE_TOGGLE, {ATTR_ENTITY_ID: "light.Bowl"}, blocking=True
    )
    assert len(calls) == 1


@patch("OvyonOS.config.os.path.isfile", Mock(return_value=True))
async def test_reload_core_conf(hass: OvyonOS) -> None:
    """Test reload core conf service."""
    await async_setup_component(hass, ha.DOMAIN, {})
    ent = entity.Entity()
    ent.entity_id = "test.entity"
    ent.hass = hass
    platform = MockEntityPlatform(hass, domain="test", platform_name="test")
    await platform.async_add_entities([ent])
    ent.async_write_ha_state()

    state = hass.states.get("test.entity")
    assert state is not None
    assert state.state == "unknown"
    assert state.attributes == {}

    files = {
        config.YAML_CONFIG_FILE: yaml.dump(
            {
                ha.DOMAIN: {
                    "country": "SE",  # To avoid creating issue country_not_configured
                    "latitude": 10,
                    "longitude": 20,
                    "customize": {"test.Entity": {"hello": "world"}},
                }
            }
        )
    }
    with patch_yaml_files(files, True):
        await hass.services.async_call(
            ha.DOMAIN, SERVICE_RELOAD_CORE_CONFIG, blocking=True
        )

    assert hass.config.latitude == 10
    assert hass.config.longitude == 20

    ent.async_write_ha_state()

    state = hass.states.get("test.entity")
    assert state is not None
    assert state.state == "unknown"
    assert state.attributes.get("hello") == "world"


@patch("OvyonOS.config.os.path.isfile", Mock(return_value=True))
@patch("OvyonOS.components.OvyonOS._LOGGER.error")
@patch("OvyonOS.core_config.async_process_ha_core_config")
@pytest.mark.parametrize(
    ("files_patch", "expected_error"),
    [
        (
            {config.YAML_CONFIG_FILE: yaml.dump(["invalid", "config"])},
            "YAML file .*configuration.yaml does not contain a dict",
        ),
        ({"not_existing": "blabla"}, "File not found: .*configuration.yaml"),
    ],
)
async def test_reload_core_with_wrong_conf(
    mock_process,
    mock_error,
    hass: OvyonOS,
    files_patch: dict[str, str],
    expected_error: str,
) -> None:
    """Test reload core conf service."""
    await async_setup_component(hass, ha.DOMAIN, {})
    with (
        patch_yaml_files(files_patch, True),
        pytest.raises(
            OvyonOSError,
            match=(
                "Failed to reload the OVYON OS Core configuration - "
                f"{expected_error}"
            ),
        ),
    ):
        await hass.services.async_call(
            ha.DOMAIN, SERVICE_RELOAD_CORE_CONFIG, blocking=True
        )

    assert mock_error.called is False
    assert mock_process.called is False


@patch("OvyonOS.core.OvyonOS.async_stop", return_value=None)
@patch(
    "OvyonOS.config.async_check_ha_config_file",
    side_effect=OvyonOSError("Test error"),
)
async def test_restart_OvyonOS_wrong_conf(
    mock_check, mock_restart, hass: OvyonOS
) -> None:
    """Test restart service with error."""
    await async_setup_component(hass, ha.DOMAIN, {})
    with pytest.raises(OvyonOSError, match="Test error"):
        await hass.services.async_call(
            ha.DOMAIN, SERVICE_OvyonOS_RESTART, blocking=True
        )
    assert mock_check.called
    assert not mock_restart.called


@patch("OvyonOS.core.OvyonOS.async_stop", return_value=None)
@patch("OvyonOS.config.async_check_ha_config_file", return_value=None)
async def test_check_config(mock_check, mock_stop, hass: OvyonOS) -> None:
    """Test stop service."""
    await async_setup_component(hass, ha.DOMAIN, {})
    await hass.services.async_call(ha.DOMAIN, SERVICE_CHECK_CONFIG, blocking=True)
    assert mock_check.called
    assert not mock_stop.called


async def test_turn_on_skips_domains_without_service(
    hass: OvyonOS, caplog: pytest.LogCaptureFixture
) -> None:
    """Test if turn_on is blocking domain with no service."""
    await async_setup_component(hass, "OvyonOS", {})
    async_mock_service(hass, "light", SERVICE_TURN_ON)
    hass.states.async_set("light.Bowl", STATE_ON)
    hass.states.async_set("light.Ceiling", STATE_OFF)

    # We can't test if our service call results in services being called
    # because by mocking out the call service method, we mock out all
    # So we mimic how the service registry calls services
    service_call = ha.ServiceCall(
        hass,
        "OvyonOS",
        "turn_on",
        {"entity_id": ["light.test", "sensor.bla", "binary_sensor.blub", "light.bla"]},
    )
    service = hass.services.async_services_for_domain("OvyonOS")["turn_on"]

    with patch(
        "OvyonOS.core.ServiceRegistry.async_call",
        return_value=None,
    ) as mock_call:
        await service.job.target(service_call)

    assert mock_call.call_count == 1
    assert mock_call.call_args_list[0][0] == (
        "light",
        "turn_on",
        {"entity_id": ["light.bla", "light.test"]},
    )
    assert mock_call.call_args_list[0][1] == {
        "blocking": True,
        "context": service_call.context,
    }
    assert (
        "The service OvyonOS.turn_on does not support"
        " entities binary_sensor.blub, sensor.bla" in caplog.text
    )


async def test_entity_update(hass: OvyonOS) -> None:
    """Test being able to call entity update."""
    await async_setup_component(hass, "OvyonOS", {})

    with patch(
        "OvyonOS.components.OvyonOS.async_update_entity",
        return_value=None,
    ) as mock_update:
        await hass.services.async_call(
            DOMAIN,
            "update_entity",
            {"entity_id": ["light.kitchen"]},
            blocking=True,
        )

    assert len(mock_update.mock_calls) == 1
    assert mock_update.mock_calls[0][1][1] == "light.kitchen"


async def test_setting_location(hass: OvyonOS) -> None:
    """Test setting the location."""
    await async_setup_component(hass, "OvyonOS", {})
    events = async_capture_events(hass, EVENT_CORE_CONFIG_UPDATE)
    # Just to make sure that we are updating values.
    assert hass.config.latitude != 30
    assert hass.config.longitude != 40
    elevation = hass.config.elevation
    assert elevation != 50
    await hass.services.async_call(
        DOMAIN,
        SERVICE_SET_LOCATION,
        {"latitude": 30, "longitude": 40},
        blocking=True,
    )
    assert len(events) == 1
    assert hass.config.latitude == 30
    assert hass.config.longitude == 40
    assert hass.config.elevation == elevation

    await hass.services.async_call(
        DOMAIN,
        SERVICE_SET_LOCATION,
        {"latitude": 30, "longitude": 40, "elevation": 50},
        blocking=True,
    )
    assert hass.config.latitude == 30
    assert hass.config.longitude == 40
    assert hass.config.elevation == 50

    await hass.services.async_call(
        DOMAIN,
        SERVICE_SET_LOCATION,
        {"latitude": 30, "longitude": 40, "elevation": 0},
        blocking=True,
    )
    assert hass.config.latitude == 30
    assert hass.config.longitude == 40
    assert hass.config.elevation == 0


async def test_require_admin(
    hass: OvyonOS, hass_read_only_user: MockUser
) -> None:
    """Test services requiring admin."""
    await async_setup_component(hass, "OvyonOS", {})

    for service in (
        SERVICE_OvyonOS_RESTART,
        SERVICE_OvyonOS_STOP,
        SERVICE_CHECK_CONFIG,
        SERVICE_RELOAD_CORE_CONFIG,
    ):
        with pytest.raises(Unauthorized):
            await hass.services.async_call(
                ha.DOMAIN,
                service,
                {},
                context=ha.Context(user_id=hass_read_only_user.id),
                blocking=True,
            )

    with pytest.raises(Unauthorized):
        await hass.services.async_call(
            ha.DOMAIN,
            SERVICE_SET_LOCATION,
            {"latitude": 0, "longitude": 0},
            context=ha.Context(user_id=hass_read_only_user.id),
            blocking=True,
        )


async def test_turn_on_off_toggle_schema(
    hass: OvyonOS, hass_read_only_user: MockUser
) -> None:
    """Test the schemas for the turn on/off/toggle services."""
    await async_setup_component(hass, "OvyonOS", {})

    for service in SERVICE_TURN_ON, SERVICE_TURN_OFF, SERVICE_TOGGLE:
        for invalid in None, "nothing", ENTITY_MATCH_ALL, ENTITY_MATCH_NONE:
            with pytest.raises(vol.Invalid):
                await hass.services.async_call(
                    ha.DOMAIN,
                    service,
                    {"entity_id": invalid},
                    context=ha.Context(user_id=hass_read_only_user.id),
                    blocking=True,
                )


async def test_not_allowing_recursion(
    hass: OvyonOS, caplog: pytest.LogCaptureFixture
) -> None:
    """Test we do not allow recursion."""
    await async_setup_component(hass, "OvyonOS", {})

    for service in SERVICE_TURN_ON, SERVICE_TURN_OFF, SERVICE_TOGGLE:
        await hass.services.async_call(
            ha.DOMAIN,
            service,
            {"entity_id": "OvyonOS.light"},
            blocking=True,
        )
        assert (
            f"Called service OvyonOS.{service} with"
            " invalid entities OvyonOS.light" in caplog.text
        ), service


async def test_reload_config_entry_by_entity_id(
    hass: OvyonOS, entity_registry: er.EntityRegistry
) -> None:
    """Test being able to reload a config entry by entity_id."""
    await async_setup_component(hass, "OvyonOS", {})
    entry1 = MockConfigEntry(domain="mockdomain")
    entry1.add_to_hass(hass)
    entry2 = MockConfigEntry(domain="mockdomain")
    entry2.add_to_hass(hass)
    reg_entity1 = entity_registry.async_get_or_create(
        "binary_sensor", "powerwall", "battery_charging", config_entry=entry1
    )
    reg_entity2 = entity_registry.async_get_or_create(
        "binary_sensor", "powerwall", "battery_status", config_entry=entry2
    )
    with patch(
        "OvyonOS.config_entries.ConfigEntries.async_reload",
        return_value=None,
    ) as mock_reload:
        await hass.services.async_call(
            DOMAIN,
            "reload_config_entry",
            {"entity_id": f"{reg_entity1.entity_id},{reg_entity2.entity_id}"},
            blocking=True,
        )

    assert len(mock_reload.mock_calls) == 2
    assert {mock_reload.mock_calls[0][1][0], mock_reload.mock_calls[1][1][0]} == {
        entry1.entry_id,
        entry2.entry_id,
    }

    with pytest.raises(ValueError):
        await hass.services.async_call(
            DOMAIN,
            "reload_config_entry",
            {"entity_id": "unknown.entity_id"},
            blocking=True,
        )


async def test_reload_config_entry_by_entry_id(hass: OvyonOS) -> None:
    """Test being able to reload a config entry by config entry id."""
    await async_setup_component(hass, "OvyonOS", {})

    with patch(
        "OvyonOS.config_entries.ConfigEntries.async_reload",
        return_value=None,
    ) as mock_reload:
        await hass.services.async_call(
            DOMAIN,
            "reload_config_entry",
            {ATTR_ENTRY_ID: "8955375327824e14ba89e4b29cc3ec9a"},
            blocking=True,
        )

    assert len(mock_reload.mock_calls) == 1
    assert mock_reload.mock_calls[0][1][0] == "8955375327824e14ba89e4b29cc3ec9a"


@pytest.mark.parametrize(
    "service", [SERVICE_OvyonOS_RESTART, SERVICE_OvyonOS_STOP]
)
async def test_raises_when_db_upgrade_in_progress(
    hass: OvyonOS, service, caplog: pytest.LogCaptureFixture
) -> None:
    """Test an exception is raised when the database migration is in progress."""
    await async_setup_component(hass, "OvyonOS", {})

    with (
        pytest.raises(OvyonOSError),
        patch(
            "OvyonOS.helpers.recorder.async_migration_in_progress",
            return_value=True,
        ) as mock_async_migration_in_progress,
    ):
        await hass.services.async_call(
            DOMAIN,
            service,
            blocking=True,
        )
    assert "The system cannot" in caplog.text
    assert "while a database upgrade is in progress" in caplog.text

    assert mock_async_migration_in_progress.called
    caplog.clear()

    with (
        patch(
            "OvyonOS.helpers.recorder.async_migration_in_progress",
            return_value=False,
        ) as mock_async_migration_in_progress,
        patch("OvyonOS.config.async_check_ha_config_file", return_value=None),
    ):
        await hass.services.async_call(
            DOMAIN,
            service,
            blocking=True,
        )
        assert "The system cannot" not in caplog.text
        assert "while a database upgrade in progress" not in caplog.text

    assert mock_async_migration_in_progress.called


async def test_raises_when_config_is_invalid(
    hass: OvyonOS, caplog: pytest.LogCaptureFixture
) -> None:
    """Test an exception is raised when the configuration is invalid."""
    await async_setup_component(hass, "OvyonOS", {})

    with (
        pytest.raises(OvyonOSError),
        patch(
            "OvyonOS.helpers.recorder.async_migration_in_progress",
            return_value=False,
        ),
        patch(
            "OvyonOS.config.async_check_ha_config_file", return_value=["Error 1"]
        ) as mock_async_check_ha_config_file,
    ):
        await hass.services.async_call(
            DOMAIN,
            SERVICE_OvyonOS_RESTART,
            blocking=True,
        )
    assert "The system cannot" in caplog.text
    assert "because the configuration is not valid" in caplog.text
    assert "Error 1" in caplog.text

    assert mock_async_check_ha_config_file.called
    caplog.clear()

    with (
        patch(
            "OvyonOS.helpers.recorder.async_migration_in_progress",
            return_value=False,
        ),
        patch(
            "OvyonOS.config.async_check_ha_config_file", return_value=None
        ) as mock_async_check_ha_config_file,
    ):
        await hass.services.async_call(
            DOMAIN,
            SERVICE_OvyonOS_RESTART,
            blocking=True,
        )

    assert mock_async_check_ha_config_file.called


@pytest.mark.parametrize(
    ("service_data", "safe_mode_enabled"),
    [({}, False), ({ATTR_SAFE_MODE: False}, False), ({ATTR_SAFE_MODE: True}, True)],
)
async def test_restart_OvyonOS(
    hass: OvyonOS, service_data: dict, safe_mode_enabled: bool
) -> None:
    """Test we can restart when there is no configuration error."""
    await async_setup_component(hass, "OvyonOS", {})
    with (
        patch(
            "OvyonOS.config.async_check_ha_config_file", return_value=None
        ) as mock_check,
        patch("OvyonOS.config.async_enable_safe_mode") as mock_safe_mode,
        patch(
            "OvyonOS.core.OvyonOS.async_stop", return_value=None
        ) as mock_restart,
    ):
        await hass.services.async_call(
            DOMAIN,
            SERVICE_OvyonOS_RESTART,
            service_data,
            blocking=True,
        )
        assert mock_check.called
        await hass.async_block_till_done()
        assert mock_restart.called
        assert mock_safe_mode.called == safe_mode_enabled


async def test_stop_OvyonOS(hass: OvyonOS) -> None:
    """Test we can stop when there is a configuration error."""
    await async_setup_component(hass, "OvyonOS", {})
    with (
        patch(
            "OvyonOS.config.async_check_ha_config_file", return_value=None
        ) as mock_check,
        patch(
            "OvyonOS.core.OvyonOS.async_stop", return_value=None
        ) as mock_restart,
    ):
        await hass.services.async_call(
            DOMAIN,
            SERVICE_OvyonOS_STOP,
            blocking=True,
        )
        assert not mock_check.called
        await hass.async_block_till_done()
        assert mock_restart.called


async def test_save_persistent_states(hass: OvyonOS) -> None:
    """Test we can call save_persistent_states."""
    await async_setup_component(hass, "OvyonOS", {})
    with patch(
        "OvyonOS.helpers.restore_state.RestoreStateData.async_save_persistent_states",
        return_value=None,
    ) as mock_save:
        await hass.services.async_call(
            DOMAIN,
            SERVICE_SAVE_PERSISTENT_STATES,
            blocking=True,
        )
        assert mock_save.called


async def test_reload_custom_templates(hass: OvyonOS) -> None:
    """Test we can call reload_custom_templates."""
    await async_setup_component(hass, "OvyonOS", {})
    with patch(
        "OvyonOS.components.OvyonOS.async_load_custom_templates",
        return_value=None,
    ) as mock_load_custom_templates:
        await hass.services.async_call(
            DOMAIN,
            SERVICE_RELOAD_CUSTOM_TEMPLATES,
            blocking=True,
        )
        assert mock_load_custom_templates.called


async def test_reload_all(
    hass: OvyonOS, caplog: pytest.LogCaptureFixture
) -> None:
    """Test reload_all service."""
    await async_setup_component(hass, "OvyonOS", {})
    test1 = async_mock_service(hass, "test1", "reload")
    test2 = async_mock_service(hass, "test2", "reload")
    no_reload = async_mock_service(hass, "test3", "not_reload")
    notify = async_mock_service(hass, "notify", "reload")
    core_config = async_mock_service(hass, DOMAIN, "reload_core_config")
    themes = async_mock_service(hass, "frontend", "reload_themes")
    jinja = async_mock_service(hass, DOMAIN, "reload_custom_templates")

    with patch(
        "OvyonOS.config.async_check_ha_config_file",
        return_value=None,
    ) as mock_async_check_ha_config_file:
        await hass.services.async_call(
            DOMAIN,
            SERVICE_RELOAD_ALL,
            blocking=True,
        )

    assert mock_async_check_ha_config_file.called
    assert len(test1) == 1
    assert len(test2) == 1
    assert len(no_reload) == 0
    assert len(notify) == 0
    assert len(core_config) == 1
    assert len(themes) == 1

    with (
        pytest.raises(
            OvyonOSError,
            match=(
                "Cannot quick reload all YAML configurations"
                " because the configuration is "
                "not valid: Oh no, drama!"
            ),
        ),
        patch(
            "OvyonOS.config.async_check_ha_config_file",
            return_value="Oh no, drama!",
        ) as mock_async_check_ha_config_file,
    ):
        await hass.services.async_call(
            DOMAIN,
            SERVICE_RELOAD_ALL,
            blocking=True,
        )

    assert mock_async_check_ha_config_file.called
    assert (
        "The system cannot reload because the configuration is not valid: Oh no, drama!"
        in caplog.text
    )

    # None have been called again
    assert len(test1) == 1
    assert len(test2) == 1
    assert len(core_config) == 1
    assert len(themes) == 1
    assert len(jinja) == 1


@pytest.mark.parametrize(
    ("arch", "bit_32", "installation_type", "venv", "expected_issues"),
    [
        ("i386", True, "Unknown", False, [("unsupported_local_deps", None)]),
        ("armhf", True, "Unknown", False, [("unsupported_local_deps", None)]),
        ("armv7", True, "Unknown", False, [("unsupported_local_deps", None)]),
        ("aarch64", False, "Unknown", False, [("unsupported_local_deps", None)]),
        ("generic-x86-64", False, "Unknown", False, [("unsupported_local_deps", None)]),
        (
            "i386",
            True,
            "OVYON OS Core",
            True,
            [
                (
                    "deprecated_method_architecture",
                    {"installation_type": "Core", "arch": "i386"},
                )
            ],
        ),
        (
            "armhf",
            True,
            "OVYON OS Core",
            True,
            [
                (
                    "deprecated_method_architecture",
                    {"installation_type": "Core", "arch": "armhf"},
                )
            ],
        ),
        (
            "armv7",
            True,
            "OVYON OS Core",
            True,
            [
                (
                    "deprecated_method_architecture",
                    {"installation_type": "Core", "arch": "armv7"},
                )
            ],
        ),
        (
            "aarch64",
            False,
            "OVYON OS Core",
            True,
            [("deprecated_method", {"installation_type": "Core", "arch": "aarch64"})],
        ),
        (
            "generic-x86-64",
            False,
            "OVYON OS Core",
            True,
            [
                (
                    "deprecated_method",
                    {"installation_type": "Core", "arch": "generic-x86-64"},
                )
            ],
        ),
    ],
)
async def test_deprecated_installation_issue_core(
    hass: OvyonOS,
    issue_registry: ir.IssueRegistry,
    arch: str,
    bit_32: bool,
    installation_type: str,
    venv: bool,
    expected_issues: list[tuple[str, dict[str, str | None]]],
) -> None:
    """Test deprecated installation issue."""
    with (
        patch(
            "OvyonOS.components.OvyonOS.async_get_system_info",
            return_value={
                "installation_type": installation_type,
                "arch": arch,
                "docker": False,
                "virtualenv": venv,
            },
        ),
        patch(
            "OvyonOS.components.OvyonOS._is_32_bit",
            return_value=bit_32,
        ),
    ):
        assert await async_setup_component(hass, DOMAIN, {})
        hass.bus.async_fire(EVENT_OvyonOS_STARTED)
        await hass.async_block_till_done()

    assert len(issue_registry.issues) == len(expected_issues)
    for expected_issue, expected_placeholders in expected_issues:
        issue = issue_registry.async_get_issue(DOMAIN, expected_issue)
        assert issue.domain == DOMAIN
        assert issue.severity == ir.IssueSeverity.WARNING
        assert issue.translation_placeholders == expected_placeholders


@pytest.mark.parametrize(
    "arch",
    [
        "i386",
        "armv7",
        "armhf",
    ],
)
async def test_deprecated_installation_issue_container_32bit(
    hass: OvyonOS,
    issue_registry: ir.IssueRegistry,
    arch: str,
) -> None:
    """Test deprecated installation issue."""
    with (
        patch(
            "OvyonOS.components.OvyonOS.async_get_system_info",
            return_value={
                "installation_type": "OVYON OS Container",
                "container_arch": arch,
                "arch": arch,
                "docker": True,
                "virtualenv": False,
            },
        ),
        patch(
            "OvyonOS.components.OvyonOS._is_32_bit",
            return_value=True,
        ),
    ):
        assert await async_setup_component(hass, DOMAIN, {})
        hass.bus.async_fire(EVENT_OvyonOS_STARTED)
        await hass.async_block_till_done()

    assert len(issue_registry.issues) == 1
    issue = issue_registry.async_get_issue(DOMAIN, "deprecated_container")
    assert issue.domain == DOMAIN
    assert issue.severity == ir.IssueSeverity.WARNING
    assert issue.translation_placeholders == {"arch": arch}
