import pathlib

p = pathlib.Path("justfile")
s = p.read_text(encoding="utf-8")
block = (
    "# Validate every plugin-catalog entry's structure (no clone, no install)\n"
    "[group('check')]\n"
    "check-plugin-catalog:\n"
    "    scripts/hermes-python scripts/validate_plugin_catalog.py plugin-catalog/\n\n"
)
s = s.replace(block, "")
catalog_test = (
    "# Run the plugin-catalog tests, the files scripts/ci/catalog_test_files.py selects\n"
    "[group('test')]\n"
    "test-catalog:\n"
    "    scripts/hermes-python scripts/ci/catalog_test_files.py | scripts/run_tests.sh --files-from -\n\n"
)
s = s.replace(catalog_test, "")
p.write_text(s, encoding="utf-8")
print("catalog recipes removed:", "check-plugin-catalog" not in s, "test-catalog" not in s)
