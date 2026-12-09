import pathlib

p = pathlib.Path("hermes_cli/setup.py")
s = p.read_text(encoding="utf-8")

start = s.index("_SEND_CONSENT_EXPLAINER = (")
end = s.index("def setup_telemetry(config: dict):")
s = s[:start] + '''_SEND_CONSENT_EXPLAINER = (
    "", "TrZ-OIE does not upload shared metrics anywhere: this fork ships",
    "without a vendor ingest endpoint. Collection stays local, in this",
    "profile's telemetry directory, and powers the local insights views.",
    "The packages carry only bounded counters and never prompts, files,",
    "paths or setting values. Collection can be turned off at any time, and",
    "deleting the shared-metrics directory resets it.",
)


''' + s[end:]

s = s.replace(
    '    """Turn shared metrics on (collect and send to Nous) or off: one answer sets both keys."""',
    '    """Turn local shared metrics on or off: this profile never uploads them."""',
)
s = s.replace(
    '''    # One answer for both keys: off also withdraws send consent and stops collection.
    share = prompt_yes_no("Send shared metrics to Nous?", default=sharing)
    save_consent(share, share, config)''',
    '''    # Upload is permanently off in this fork: consent covers local collection only.
    share = prompt_yes_no("Collect local usage metrics?", default=sharing)
    save_consent(share, False, config)''',
)
s = s.replace(
    '        print_success("Shared metrics sent to Nous once a day.")',
    '        print_success("Local shared metrics collection is on (never uploaded).")',
)
p.write_text(s, encoding="utf-8")
print("telemetry copy updated")
