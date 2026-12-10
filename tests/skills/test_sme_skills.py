"""Tests for SME skills, ledger reconciliation script, and SME config presets."""
from __future__ import annotations

import importlib.util
import json
import sys
from decimal import Decimal
from pathlib import Path

import pytest

import hermes_yaml as yaml
from hermes_cli.config_defaults import DEFAULT_CONFIG

REPO = Path(__file__).resolve().parents[2]
RECONCILE_PATH = REPO / "optional-skills" / "sme" / "vn-invoice-ops" / "scripts" / "reconcile_ledger.py"

_spec = importlib.util.spec_from_file_location("reconcile_ledger", RECONCILE_PATH)
assert _spec is not None and _spec.loader is not None
reconcile_ledger = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = reconcile_ledger
_spec.loader.exec_module(reconcile_ledger)


def test_parse_amount_handles_vn_and_us_formats():
    assert reconcile_ledger.parse_amount("1.500.000") == Decimal("1500000")
    assert reconcile_ledger.parse_amount("1,500,000 đ") == Decimal("1500000")
    assert reconcile_ledger.parse_amount("250.50") == Decimal("250.50")
    assert reconcile_ledger.parse_amount("1500,75") == Decimal("1500.75")
    assert reconcile_ledger.parse_amount("") == Decimal("0")


def test_reconcile_identifies_matched_underpaid_unpaid_duplicate_and_unmatched(tmp_path):
    inv = tmp_path / "invoices.csv"
    pay = tmp_path / "payments.csv"

    inv.write_text(
        "id,vendor,amount\n"
        "HD-001,Cong ty A,1.000.000\n"
        "HD-002,Cong ty B,2.500.000\n"
        "HD-003,Cong ty C,500.000\n",
        encoding="utf-8",
    )
    pay.write_text(
        "invoice_id,amount,ref\n"
        "HD-001,600.000,TX1\n"
        "HD-001,400.000,TX2\n"
        "HD-002,2.000.000,TX3\n"
        "HD-999,150.000,TX4\n",
        encoding="utf-8",
    )

    report = reconcile_ledger.reconcile(inv, pay, tolerance=Decimal("0"))
    assert report["summary"]["invoice_count"] == 3
    assert report["summary"]["matched_count"] == 1
    assert report["matched_ids"] == ["HD-001"]
    assert report["multiple_payment_invoices"] == {"HD-001": 2}
    assert len(report["unmatched_payments"]) == 1
    assert report["unmatched_payments"][0]["invoice_id"] == "HD-999"

    by_id = {d["invoice_id"]: d for d in report["discrepancies"]}
    assert by_id["HD-002"]["status"] == "underpaid"
    assert by_id["HD-002"]["delta"] == "-500000"
    assert by_id["HD-003"]["status"] == "unpaid"

    md = reconcile_ledger.format_markdown(report)
    assert "HD-002" in md and "HD-003" in md


def test_reconcile_cli_json_output(tmp_path, capsys):
    inv = tmp_path / "inv.csv"
    pay = tmp_path / "pay.csv"
    inv.write_text("id,amount\nHD-10,100000\n", encoding="utf-8")
    pay.write_text("invoice_id,amount\nHD-10,99000\n", encoding="utf-8")

    rc = reconcile_ledger.main(["--invoices", str(inv), "--payments", str(pay), "--tolerance", "1100", "--format", "json"])
    assert rc == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["summary"]["matched_count"] == 1


@pytest.mark.parametrize(
    "preset_path",
    sorted((REPO / "presets" / "sme").glob("*.yaml")),
    ids=lambda p: p.name,
)
def test_sme_presets_use_known_config_roots_and_disable_telemetry_send(preset_path: Path):
    data = yaml.safe_load(preset_path.read_text(encoding="utf-8"))
    assert isinstance(data, dict)
    known_roots = set(DEFAULT_CONFIG.keys())
    unknown = set(data.keys()) - known_roots
    assert not unknown, f"{preset_path.name} has unknown root keys: {unknown}"
    for key, val in data.items():
        if isinstance(DEFAULT_CONFIG.get(key), dict):
            assert isinstance(val, dict), f"{preset_path.name}:{key} must be a mapping"
            for sub_key, sub_val in val.items():
                if sub_key in DEFAULT_CONFIG[key] and isinstance(DEFAULT_CONFIG[key][sub_key], dict):
                    assert isinstance(sub_val, dict), f"{preset_path.name}:{key}.{sub_key} must be a mapping"
    assert data["telemetry"]["shared_metrics"]["send"] is False
    assert data["security"]["redact_secrets"] is True
