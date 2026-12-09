import pathlib

c = pathlib.Path("hermes_cli/console_engine.py")
s = c.read_text(encoding="utf-8")
s = s.replace('    "portal": (_CliSurface("adder", "hermes_cli.portal_cli", "add_parser"), "info, tools"),\n', "")
c.write_text(s, encoding="utf-8")

p = pathlib.Path("hermes_cli/portal_cli.py")
if p.exists():
    p.unlink()
    print("removed portal_cli.py")
print("console engine cleaned")
