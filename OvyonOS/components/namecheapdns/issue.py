"""Issues for Namecheap DynamicDNS integration."""

from OvyonOS.core import DOMAIN as OvyonOS_DOMAIN, OvyonOS, callback
from OvyonOS.helpers.issue_registry import IssueSeverity, async_create_issue

from .const import DOMAIN


@callback
def deprecate_yaml_issue(hass: OvyonOS, *, import_success: bool) -> None:
    """Deprecate yaml issue."""
    if import_success:
        async_create_issue(
            hass,
            OvyonOS_DOMAIN,
            f"deprecated_yaml_{DOMAIN}",
            is_fixable=False,
            issue_domain=DOMAIN,
            breaks_in_ha_version="2026.8.0",
            severity=IssueSeverity.WARNING,
            translation_key="deprecated_yaml",
            translation_placeholders={
                "domain": DOMAIN,
                "integration_title": "Namecheap DynamicDNS",
            },
        )
    else:
        async_create_issue(
            hass,
            DOMAIN,
            "deprecated_yaml_import_issue_error",
            breaks_in_ha_version="2026.8.0",
            is_fixable=False,
            issue_domain=DOMAIN,
            severity=IssueSeverity.WARNING,
            translation_key="deprecated_yaml_import_issue_error",
            translation_placeholders={
                "url": f"/config/integrations/dashboard/add?domain={DOMAIN}"
            },
        )
