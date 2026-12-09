import pathlib
import re

p = pathlib.Path("hermes_cli/setup_quick.py")
s = p.read_text(encoding="utf-8")


def cut(start_marker: str, end_marker: str) -> None:
    global s
    start = s.index(start_marker)
    end = s.index(end_marker, start)
    s = s[:start] + s[end:]


cut("def _run_nous_flow(", "def _run_portal_one_shot(")
cut("def _run_portal_one_shot(", "def _imported_model_label(")
cut("def _quick_setup_nous_portal(", "def _claim_free_tier(")
cut("def _claim_free_tier(", "def _own_provider(")

s = s.replace(
    '''_POWER_ROWS: tuple[tuple[str, str], ...] = (
    ("imported", "Keep my imported model ({label})"),
    ("free", "Free, start now — no account, no API key"),
    ("portal", "Sign in to portal — 300+ models + web, image, browser tools"),
    ("own", "Use my own API key or a subscription (ChatGPT, OpenCode Go, …)"),
)
_POWER_FLOWS = {
    "imported": lambda config: None,
    "free": _claim_free_tier,
    "portal": lambda config: _quick_setup_nous_portal(config),
    "own": _own_provider,
}''',
    '''_POWER_ROWS: tuple[tuple[str, str], ...] = (
    ("imported", "Keep my imported model ({label})"),
    ("own", "Use my own API key or a subscription (OpenRouter, OpenAI, Claude, local models, …)"),
)
_POWER_FLOWS = {
    "imported": lambda config: None,
    "own": _own_provider,
}''',
)

s = s.replace(
    '''def first_run_power_rows(config: dict, imported_from: str = "") -> list[tuple[str, str]]:
    """The power choices a first run can offer here: a model an agent import brought (with working
    credentials), the free tier when this person can claim it, then the two sign-up routes."""
    from hermes_cli.welcome_trial import claim_blocker

    imported = _imported_model_label(config) if imported_from else ""
    offered = {"imported": bool(imported), "free": claim_blocker(surface="cli_setup") is None}
    return [(key, label.format(label=imported)) for key, label in _POWER_ROWS if offered.get(key, True)]''',
    '''def first_run_power_rows(config: dict, imported_from: str = "") -> list[tuple[str, str]]:
    """The power choices a first run can offer here: a model an agent import brought (with working
    credentials), or the user's own provider."""
    imported = _imported_model_label(config) if imported_from else ""
    offered = {"imported": bool(imported)}
    return [(key, label.format(label=imported)) for key, label in _POWER_ROWS if offered.get(key, True)]''',
)

# The primer no longer knows about the removed anonymous tier.
s = s.replace('''    from hermes_cli import anon_auth
    from hermes_cli.auth import resolve_provider''', '''    from hermes_cli.auth import resolve_provider''')
s = s.replace('''        provider = resolve_provider()
        # On the free tier the welcome host serves only ``nous/welcome`` (``pin_model_for_route``).
        name = anon_auth.trial_model() if provider == "nous" and anon_auth.trial_model() else configured
        free = " (free)" if name == anon_auth.GUEST_MODEL else ""
        print_success(f"Hermes is ready. Model: {name}{free}" if name else "Hermes is ready.")''',
              '''        resolve_provider()
        print_success(f"TrZ-OIE is ready. Model: {configured}" if configured else "TrZ-OIE is ready.")''')

s = s.replace('def _run_first_time_quick_setup(config: dict, hermes_home, is_existing: bool, power: str = "portal")',
              'def _run_first_time_quick_setup(config: dict, hermes_home, is_existing: bool, power: str = "own")')

p.write_text(s, encoding="utf-8")
print("setup_quick cleaned; nous refs:", len(re.findall(r"(?i)nous", s)))
