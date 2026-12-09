import pathlib

REPLS = [
    ("https://github.com/NousResearch/hermes-agent", "https://github.com/SlncTrZ/TrZ-OIE"),
    ("github.com/NousResearch/hermes-agent", "github.com/SlncTrZ/TrZ-OIE"),
    ("NousResearch/hermes-agent", "SlncTrZ/TrZ-OIE"),
    ("https://hermes-agent.nousresearch.com", "https://github.com/SlncTrZ/TrZ-OIE"),
    ("https://hermes-assets.nousresearch.com", "https://github.com/SlncTrZ/TrZ-OIE/releases"),
    ("nousresearch.com", ""),
    ("Nous Research", "TrZ-OIE"),
]

changed = 0
for root in (pathlib.Path("scripts/releases"), pathlib.Path("scripts/termux"), pathlib.Path("scripts/gen-bootstrap-pins.py")):
    files = [root] if root.is_file() else list(root.rglob("*"))
    for p in files:
        if not p.is_file():
            continue
        try:
            raw = p.read_bytes()
        except OSError:
            continue
        if b"\0" in raw[:4096]:
            continue
        text = raw.decode("utf-8", errors="surrogateescape")
        new = text
        for old, rep in REPLS:
            new = new.replace(old, rep)
        if new != text:
            p.write_bytes(new.encode("utf-8", errors="surrogateescape"))
            changed += 1
print("scrubbed", changed)
