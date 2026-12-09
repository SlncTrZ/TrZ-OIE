import pathlib

# setup.py: drop the dead import.
p = pathlib.Path("hermes_cli/setup.py")
s = p.read_text(encoding="utf-8")
s = s.replace("from hermes_cli.setup_quick import _run_portal_one_shot, _run_quick_setup",
              "from hermes_cli.setup_quick import _run_quick_setup")
p.write_text(s, encoding="utf-8")

# subcommands/setup.py: remove the removed provider's one-shot flag.
q = pathlib.Path("hermes_cli/subcommands/setup.py")
t = q.read_text(encoding="utf-8")
t = t.replace('''    setup_parser.add_argument(
        "--portal", action="store_true",
        help="One-shot portal setup: log in via OAuth, pick a Nous "
        "model, set Nous as the inference provider, and opt into the Tool "
        "Gateway. Skips the rest of the wizard.")
''', "")
q.write_text(t, encoding="utf-8")

# main.py: no `portal` command, and no stale hint.
m = pathlib.Path("hermes_cli/main.py")
u = m.read_text(encoding="utf-8")
u = u.replace('''    from hermes_cli.portal_cli import add_parser as _add_portal_parser
    _add_portal_parser(subparsers)

''', "")
u = u.replace('"pets", "plugins", "portal", "profile"', '"pets", "plugins", "profile"')
u = u.replace('print("No provider is set up yet — pick one below. (portal works without an API key.)")',
              'print("No provider is set up yet — pick one below.")')
m.write_text(u, encoding="utf-8")

# portal_cli is now unreachable from the CLI.
c = pathlib.Path("hermes_cli/portal_cli.py")
v = c.read_text(encoding="utf-8")
v = v.replace("from hermes_cli.setup import _run_portal_one_shot", "")
c.write_text(v, encoding="utf-8")
print("portal surfaces removed")
