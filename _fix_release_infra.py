import pathlib

a = pathlib.Path("scripts/releases/authors_legacy.py")
lines = a.read_text(encoding="utf-8").splitlines(keepends=True)
kept = [ln for ln in lines if "nousresearch" not in ln and '"hermes@": "NousResearch"' not in ln]
a.write_text("".join(kept), encoding="utf-8")

c = pathlib.Path("scripts/releases/channels.py")
s = c.read_text(encoding="utf-8").replace('f"NousResearch.{pascal}"', 'f"SlncTrZ.{pascal}"')
c.write_text(s, encoding="utf-8")

d = pathlib.Path("scripts/releases/docker.py")
t = d.read_text(encoding="utf-8").replace('IMAGE = "nousresearch/hermes-agent"', 'IMAGE = "slnctrz/trz-oie"')
d.write_text(t, encoding="utf-8")
print("release infra cleaned")
