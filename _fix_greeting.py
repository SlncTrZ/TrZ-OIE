import pathlib

p = pathlib.Path("agent/onboarding_text.py")
s = p.read_text(encoding="utf-8").replace("Hermes", "TrZ-OIE")
p.write_text(s, encoding="utf-8")
print("greetings rebranded")
