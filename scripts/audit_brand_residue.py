"""Audit: no Nous Research branding or credentials outside the allowlist.

Run from the repo root: ``python scripts/audit_brand_residue.py``.
Exit code 1 when an unexpected match appears, so CI can gate on it.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

PATTERN = re.compile(r"nousresearch|nous research", re.IGNORECASE)

# Each entry: path prefix -> why the mention must stay.
ALLOW = {
    "LICENSE": "MIT copyright + fork notice of the upstream project (legally required)",
    "NOTICE.md": "fork attribution and change log",
    "README.md": "states that TrZ-OIE is a fork of the upstream project",
    "docs/": "docs may name the upstream project it forked from",
    "uv.lock": "third-party dependency URL (misaki fork), not product branding",
    "pyproject.toml": "third-party dependency URL (misaki fork), not product branding",
    "scripts/audit_brand_residue.py": "the auditor itself defines the pattern it forbids",
    "pnpm-lock.yaml": "specifier of the MIT npm UI package in use",
    "pnpm-workspace.yaml": "release-age exemption for the MIT npm UI package in use",
    "web/": "imports of the MIT npm UI package (@nous-research/ui)",
    "tests/": "fixtures simulate the upstream repo/model identifiers they exercise",
    "tests-js/": "fixtures simulate the upstream repo identifiers they exercise",
    "evals/": "developer harness fixtures that name the upstream project they probe",
    "plugins/config_backends/remote/vendor/": "attribution for vendored third-party conformance fixtures",
    "skills/": "bundled skills that vendor MIT code keep its copyright notice",
    "optional-skills/": "skills cite external upstream projects by name",
    "plugins/security-guidance/": "MIT attribution for ported third-party code",
    "apps/desktop/src/lib/": "test fixtures for git/plugin URL parsing",
    "apps/desktop/src/app/": "test fixtures for plugin install/detection",
    "apps/desktop/src/components/": "test fixtures for plugin detection",
    "apps/desktop/src/contrib/": "test fixtures for plugin install origin",
    "apps/desktop/src/plugins/": "license of vendored plugin + upstream plugin example link",
}


def tracked_files() -> list[str]:
    out = subprocess.run(["git", "ls-files", "-z"], capture_output=True, check=True).stdout
    return [p for p in out.decode("utf-8").split("\0") if p]


def allowed(path: str) -> str | None:
    for prefix, reason in ALLOW.items():
        if path == prefix.rstrip("/") or path.startswith(prefix):
            return reason
    return None


def main() -> int:
    unexpected: list[tuple[str, int, str]] = []
    allowed_hits = 0
    files = tracked_files()
    for rel in files:
        path = Path(rel)
        try:
            raw = path.read_bytes()
        except OSError:
            continue
        if b"\0" in raw[:8192]:
            continue
        text = raw.decode("utf-8", errors="replace")
        if not PATTERN.search(text):
            continue
        if allowed(rel):
            allowed_hits += 1
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            if PATTERN.search(line):
                unexpected.append((rel, lineno, line.strip()[:140]))

    print(f"tracked files scanned: {len(files)}")
    print(f"allowed mentions (attribution/dependencies/test fixtures): {allowed_hits}")
    if unexpected:
        print(f"UNEXPECTED mentions: {len(unexpected)}")
        for rel, lineno, line in unexpected[:40]:
            print(f"  {rel}:{lineno}: {line}")
        return 1
    print("OK: no unexpected Nous Research branding or credentials")
    return 0


if __name__ == "__main__":
    sys.exit(main())
