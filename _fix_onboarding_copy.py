import pathlib

p = pathlib.Path("agent/onboarding_text.py")
s = p.read_text(encoding="utf-8")
s = s.replace("Nous blue", "ocean blue")
p.write_text(s, encoding="utf-8")
print("onboarding accent fixed; remaining nous:", s.lower().count("nous"))
