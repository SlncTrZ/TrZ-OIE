import pathlib

p = pathlib.Path("tests/hermes_cli/test_cli_first_run_setup.py")
s = p.read_text(encoding="utf-8")
s = s[: s.index("def _bench_nous_pool(")].rstrip() + "\n"
s = s.replace('"reasoning_overrides": {"hermes-4-405b": "high"}', '"reasoning_overrides": {"anthropic/claude-sonnet-4.5": "high"}')
s = s.replace('lambda: {"model": {"provider": "nous", "default": "hermes-4-405b"}})',
              'lambda: {"model": {"provider": "openrouter", "default": "anthropic/claude-sonnet-4.5"}})')
p.write_text(s, encoding="utf-8")
print("nous-specific first-run tests dropped")
