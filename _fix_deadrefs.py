import pathlib
import re

j = pathlib.Path("justfile")
s = j.read_text(encoding="utf-8")
# Drop recipes that operated on the removed vendor plugin catalog.
s = re.sub(r"\n# Validate every plugin-catalog entry's structure.*?\ncheck-plugin-catalog:\n(?:    .*\n)+", "\n", s)
s = re.sub(r"\n# Run the plugin-catalog tests.*?\n(?:[a-z-]+:\n)?(?:    .*\n)+", "\n", s)
j.write_text(s, encoding="utf-8")

w = pathlib.Path("web/src/pages/PluginsPage.tsx")
t = w.read_text(encoding="utf-8")
t = t.replace("https://github.com/SlncTrZ/TrZ-OIE/tree/main/docs/user-guide/features/plugin-catalog",
              "https://github.com/SlncTrZ/TrZ-OIE/tree/main/plugins")
w.write_text(t, encoding="utf-8")
print("justfile + plugins page cleaned")
