import pathlib
import re

new_line = '    first_run_pick_provider: "You\'ll pick a provider and a model (your own API key, a subscription, or a local endpoint)."'

count = 0
for p in pathlib.Path("locales").glob("*.yaml"):
    s = p.read_text(encoding="utf-8")
    n = re.sub(r'^    first_run_pick_provider: .*$', new_line, s, flags=re.M)
    if n != s:
        p.write_text(n, encoding="utf-8")
        count += 1
print("locales updated:", count)

# The first-run test used the removed provider as its fixture.
t = pathlib.Path("tests/hermes_cli/test_cli_first_run_setup.py")
s = t.read_text(encoding="utf-8")
s = s.replace('lambda: {"model": {"provider": "nous", "default": "hermes-4-405b"}},',
              'lambda: {"model": {"provider": "openrouter", "default": "anthropic/claude-sonnet-4.5"}},')
s = s.replace('''            "provider": "nous",
            "api_key": "portal-token",
            "base_url": "",
            "source": "oauth",''',
              '''            "provider": "openrouter",
            "api_key": "test-key",
            "base_url": "https://openrouter.ai/api/v1",
            "source": "api_key",''')
s = s.replace('assert shell.requested_provider == "nous"', 'assert shell.requested_provider == "openrouter"')
s = s.replace('assert shell.model == "hermes-4-405b"', 'assert shell.model == "anthropic/claude-sonnet-4.5"')
t.write_text(s, encoding="utf-8")
print("first-run test fixture updated")
