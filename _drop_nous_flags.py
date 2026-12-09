import pathlib
import re

# model.py: the removed provider's login flags only.
p = pathlib.Path("hermes_cli/subcommands/model.py")
s = p.read_text(encoding="utf-8")
start = s.index('    model_parser.add_argument(\n        "--portal-url"')
end = s.index('    model_parser.set_defaults(func=cmd_model)')
s = s[:start] + s[end:]
p.write_text(s, encoding="utf-8")

# login.py: deprecated shim keeps --provider only.
q = pathlib.Path("hermes_cli/subcommands/login.py")
t = q.read_text(encoding="utf-8")
start = t.index('    login_parser.add_argument("--portal-url"')
end = t.index('    login_parser.set_defaults(func=cmd_login)')
t = t[:start] + t[end:]
q.write_text(t, encoding="utf-8")

# auth add: drop the vendor-specific endpoint flags (generic OAuth flags stay).
a = pathlib.Path("hermes_cli/subcommands/auth.py")
u = a.read_text(encoding="utf-8")
for line in (
    '    auth_add.add_argument("--portal-url", help="Nous portal base URL")\n',
    '    auth_add.add_argument("--inference-url", help="Nous inference base URL")\n',
    '    auth_add.add_argument("--client-id", help="OAuth client id")\n',
    '    auth_add.add_argument("--scope", help="OAuth scope override")\n',
):
    u = u.replace(line, "")
a.write_text(u, encoding="utf-8")

# webapp register: no vendor portal override.
w = pathlib.Path("hermes_cli/subcommands/webapp.py")
v = w.read_text(encoding="utf-8")
v = v.replace('''    register_parser.add_argument(
        "--portal-url",
        dest="portal_url",
        default=None,
        metavar="URL",
        help="Override the portal base URL (default: the portal you logged into or HERMES_DASHBOARD_PORTAL_URL)",
    )
''', "")
w.write_text(v, encoding="utf-8")

# dashboard register: the portal URL is no longer configurable from the CLI.
d = pathlib.Path("hermes_cli/subcommands/dashboard.py")
x = d.read_text(encoding="utf-8")
x = re.sub(r'''    register\.add_argument\(\n        "--portal-url".*?\n    \)\n''', "", x, flags=re.S)
d.write_text(x, encoding="utf-8")
print("nous flags removed")
