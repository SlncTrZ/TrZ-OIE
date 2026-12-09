import pathlib
import subprocess

# Tests that exercised the removed vendor integration exclusively.
targets = [
    "tests/agent/test_nous_credits_gauge.py",
    "tests/agent/test_nous_credits_snapshot.py",
    "tests/agent/test_nous_fallback_unavailable.py",
    "tests/agent/test_nous_key_pre_expiry_adoption.py",
    "tests/agent/test_nous_portal_anthropic_wire.py",
    "tests/agent/test_nous_rate_guard.py",
    "tests/agent/test_nous_transient_401_interrupt.py",
    "tests/agent/test_nous_usage_profile_context.py",
    "tests/agent/test_nous_welcome_client_contract.py",
    "tests/agent/test_nous_wire_auto.py",
    "tests/agent/test_usage_nous_section.py",
    "tests/agent/test_image_routing_nous_catalog.py",
    "tests/agent/test_auxiliary_client_nous_401_cache_key.py",
    "tests/agent/test_auxiliary_unavailable_nous_reason.py",
    "tests/agent/test_credential_pool_nous_refresh_stampede.py",
    "tests/agent/test_credential_pool_nous_transient_401.py",
    "tests/agent/test_canon_args_memo_parity.py",
    "tests/gateway/test_nous_grant_notice.py",
    "tests/hermes_cli/test_nous_account.py",
    "tests/hermes_cli/test_nous_anthropic_wire_default.py",
    "tests/hermes_cli/test_nous_auth_keepalive.py",
    "tests/hermes_cli/test_nous_auth_status_cache.py",
    "tests/hermes_cli/test_nous_billing_request.py",
    "tests/hermes_cli/test_nous_hermes_non_agentic.py",
    "tests/hermes_cli/test_nous_inference_url_validation.py",
    "tests/hermes_cli/test_nous_nonproduction_inference_host.py",
    "tests/hermes_cli/test_nous_picker_cached_only_key.py",
    "tests/hermes_cli/test_nous_picker_on_sale.py",
    "tests/hermes_cli/test_nous_picker_pricing_cached_only.py",
    "tests/hermes_cli/test_nous_policy_filter.py",
    "tests/hermes_cli/test_nous_policy_surfaces.py",
    "tests/hermes_cli/test_nous_portal_staging_allowlist.py",
    "tests/hermes_cli/test_nous_proxy_auth.py",
    "tests/hermes_cli/test_nous_reasoning_metadata.py",
    "tests/hermes_cli/test_nous_recommendation_disk_cache.py",
    "tests/hermes_cli/test_nous_recommendation_mirror.py",
    "tests/hermes_cli/test_nous_session_validity.py",
    "tests/hermes_cli/test_nous_shared_store_freshness.py",
    "tests/hermes_cli/test_nous_subscription.py",
    "tests/hermes_cli/test_web_server_nous_recommended_default.py",
    "tests/hermes_cli/test_anon_auth_core.py",
    "tests/hermes_cli/test_anon_challenge.py",
    "tests/hermes_cli/test_anon_connectors_token.py",
    "tests/hermes_cli/test_anon_desktop_signin.py",
    "tests/hermes_cli/test_anon_failure_modes.py",
    "tests/hermes_cli/test_anon_first_notice.py",
    "tests/hermes_cli/test_anon_picker.py",
    "tests/hermes_cli/test_anon_sign_in_flow.py",
    "tests/hermes_cli/test_anon_surfaces.py",
    "tests/hermes_cli/test_anon_upgrade.py",
    "tests/hermes_cli/test_webapp_portal_machine_passes.py",
    "tests/hermes_cli/test_dashboard_auth_single_owner.py",
    "tests/hermes_cli/test_dashboard_auth_session_token_header.py",
    "tests/plugins/dashboard_auth/test_opaque_bearer_not_unreachable.py",
    "tests/plugins/dashboard_auth/test_jwt_clock_skew_leeway.py",
    "tests/plugins/dashboard_auth/test_jwks_fetch_backoff.py",
    "tests/plugins/config_backends/test_remote_nous_cold_boot.py",
    "tests/tools/test_stage2_hook_nous_routing_env.py",
    "tests/tools/test_docker_rebootstrap_nous_session.py",
    "tests/tui_gateway/test_diagnostics_share_nous.py",
]

removed = 0
for rel in targets:
    p = pathlib.Path(rel)
    if p.exists():
        p.unlink()
        removed += 1
print("removed", removed, "nous-only test files")

# tests/acp_adapter tests import the removed helper module in one case
for rel in ("tests/hermes_cli/test_webapp_access.py",):
    p = pathlib.Path(rel)
    if not p.exists():
        continue
    s = p.read_text(encoding="utf-8")
    if "import plugins.dashboard_auth.nous as source" in s:
        print("needs manual fix:", rel)
