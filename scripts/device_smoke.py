"""Independent-device smoke check for TrZ-OIE.

Run with the checkout's interpreter (after `uv sync` / PM activate):

    python scripts/device_smoke.py

Checks that the fork boots, exposes the TrZ-OIE CLI, carries no vendor provider,
and no longer offers vendor endpoints or upload telemetry. Exit code 1 on any
failure so a device test can gate on it.
"""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

failures: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}" + (f" — {detail}" if detail else ""))
    if not ok:
        failures.append(name)


_TEMP_HOME: tempfile.TemporaryDirectory[str] | None = None


def _isolated_home() -> str:
    """Point HERMES_HOME at a scratch dir removed when this process exits."""
    global _TEMP_HOME
    _TEMP_HOME = tempfile.TemporaryDirectory(prefix="trz-oie-smoke-")
    os.environ["HERMES_HOME"] = _TEMP_HOME.name
    return _TEMP_HOME.name


def main() -> int:
    _isolated_home()

    try:
        import cli  # noqa: F401
        import hermes_cli.main  # noqa: F401
        import providers
        from hermes_cli import auth_constants
    except ImportError as exc:  # pragma: no cover - environment failure
        check("core imports", False, str(exc))
        return 1

    check("core imports", True)

    ids = sorted(p.name for p in providers.list_providers())
    check("provider registry loaded", len(ids) > 20, f"{len(ids)} providers")
    vendor_ids = [i for i in ids if "nous" in i.lower()]
    check("no vendor provider", not vendor_ids, f"found: {vendor_ids}" if vendor_ids else "clean")

    check("vendor portal endpoint removed", auth_constants.DEFAULT_NOUS_PORTAL_URL == "")
    check("vendor inference endpoint removed", auth_constants.DEFAULT_NOUS_INFERENCE_URL == "")
    check("vendor client id removed", auth_constants.DEFAULT_NOUS_CLIENT_ID == "")

    from hermes_cli.config_defaults import DEFAULT_CONFIG

    metrics = DEFAULT_CONFIG["telemetry"]["shared_metrics"]
    check("no telemetry upload", metrics["endpoint"] == "" and metrics["send"] is False)

    from hermes_cli.update_cmd_git import OFFICIAL_REPO_URL

    check("update source is TrZ-OIE", "SlncTrZ/TrZ-OIE" in OFFICIAL_REPO_URL, OFFICIAL_REPO_URL)

    from hermes_cli import web_server_oauth
    oauth_ids = [row.get("id") for row in web_server_oauth._OAUTH_PROVIDER_CATALOG]
    check("no vendor OAuth in dashboard", "nous" not in oauth_ids, f"{len(oauth_ids)} providers")

    from tools.skills_hub_official import OptionalSkillSource
    check("official skills repo is TrZ-OIE", OptionalSkillSource.OFFICIAL_REPO == "SlncTrZ/TrZ-OIE",
          OptionalSkillSource.OFFICIAL_REPO)

    sme_presets = sorted((ROOT / "presets" / "sme").glob("*.yaml"))
    check("SME presets present", len(sme_presets) >= 3, f"{len(sme_presets)} presets")

    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "audit_brand_residue.py")],
        capture_output=True, text=True, cwd=ROOT,
    )
    check("brand residue audit", result.returncode == 0, result.stdout.strip().splitlines()[-1] if result.stdout else "")

    print()
    if failures:
        print(f"FAILED: {len(failures)} check(s): {', '.join(failures)}")
        return 1
    print("OK: device smoke checks passed")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    finally:
        if _TEMP_HOME is not None:
            _TEMP_HOME.cleanup()
