"""Deterministic CSV invoice-vs-payment reconciliation helper for SME accounting."""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from dataclasses import asdict, dataclass
from decimal import Decimal, InvalidOperation
from pathlib import Path

_NUM_RE = re.compile(r"[^\d.\-]")


def parse_amount(raw: str | int | float) -> Decimal:
    """Parse common VN/US currency strings into a Decimal."""
    if isinstance(raw, (int, float)):
        return Decimal(str(raw))
    text = str(raw or "").strip()
    if not text:
        return Decimal("0")
    # Handle Vietnamese "1.500.000" (dot as thousands separator when 3 digits follow each dot and no comma)
    if "," not in text and text.count(".") >= 1:
        parts = text.split(".")
        if all(len(p) == 3 and p.isdigit() for p in parts[1:]):
            text = "".join(parts)
    # Handle "1,500,000" vs "1500,50"
    if "," in text and "." not in text:
        parts = text.split(",")
        if len(parts) == 2 and len(parts[1]) in (1, 2):
            text = parts[0] + "." + parts[1]
        else:
            text = "".join(parts)
    else:
        text = text.replace(",", "")
    cleaned = _NUM_RE.sub("", text)
    if not cleaned or cleaned == "-":
        return Decimal("0")
    try:
        return Decimal(cleaned)
    except InvalidOperation as exc:
        raise ValueError(f"Cannot parse amount: {raw!r}") from exc


def _pick(row: dict[str, str], keys: tuple[str, ...]) -> str:
    lower = {k.strip().lower(): (v or "").strip() for k, v in row.items() if k is not None}
    for k in keys:
        if k in lower and lower[k]:
            return lower[k]
    return ""


@dataclass
class Discrepancy:
    invoice_id: str
    vendor: str
    invoiced: str
    paid: str
    delta: str
    status: str


def reconcile(invoices_path: Path, payments_path: Path, *, tolerance: Decimal = Decimal("0")) -> dict:
    invoices: dict[str, dict] = {}
    with invoices_path.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            inv_id = _pick(row, ("id", "invoice_id", "invoice_no", "so_hd"))
            if not inv_id:
                continue
            amt = parse_amount(_pick(row, ("amount", "total", "so_tien")) or "0")
            vendor = _pick(row, ("vendor", "customer", "partner", "khach_hang", "ncc"))
            if inv_id in invoices:
                invoices[inv_id]["amount"] += amt
            else:
                invoices[inv_id] = {"amount": amt, "vendor": vendor}

    paid_by_inv: dict[str, Decimal] = defaultdict(Decimal)
    payment_counts: dict[str, int] = defaultdict(int)
    unmatched: list[dict] = []

    with payments_path.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            inv_id = _pick(row, ("invoice_id", "id", "invoice_no", "so_hd"))
            amt = parse_amount(_pick(row, ("amount", "paid", "so_tien")) or "0")
            ref = _pick(row, ("ref", "reference", "ma_gd"))
            if not inv_id or inv_id not in invoices:
                unmatched.append({"invoice_id": inv_id or "(blank)", "amount": str(amt), "ref": ref})
                continue
            paid_by_inv[inv_id] += amt
            payment_counts[inv_id] += 1

    matched: list[str] = []
    discrepancies: list[Discrepancy] = []
    total_invoiced = Decimal("0")
    total_paid_matched = Decimal("0")

    for inv_id, info in sorted(invoices.items()):
        inv_amt: Decimal = info["amount"]
        paid_amt: Decimal = paid_by_inv.get(inv_id, Decimal("0"))
        total_invoiced += inv_amt
        total_paid_matched += paid_amt
        diff = paid_amt - inv_amt
        if abs(diff) <= tolerance:
            matched.append(inv_id)
            continue
        if paid_amt == 0:
            status = "unpaid"
        elif diff < 0:
            status = "underpaid"
        else:
            status = "overpaid"
        discrepancies.append(
            Discrepancy(
                invoice_id=inv_id,
                vendor=info["vendor"],
                invoiced=str(inv_amt),
                paid=str(paid_amt),
                delta=str(diff),
                status=status,
            )
        )

    duplicates = {k: c for k, c in sorted(payment_counts.items()) if c > 1}
    return {
        "summary": {
            "invoice_count": len(invoices),
            "matched_count": len(matched),
            "discrepancy_count": len(discrepancies),
            "unmatched_payment_count": len(unmatched),
            "total_invoiced": str(total_invoiced),
            "total_paid_on_invoices": str(total_paid_matched),
            "tolerance": str(tolerance),
        },
        "matched_ids": matched,
        "discrepancies": [asdict(d) for d in discrepancies],
        "multiple_payment_invoices": duplicates,
        "unmatched_payments": unmatched,
    }


def format_markdown(report: dict) -> str:
    s = report["summary"]
    lines = [
        "# Báo cáo đối soát hoá đơn",
        "",
        f"- Tổng hoá đơn: **{s['invoice_count']}** | Khớp: **{s['matched_count']}** | Chênh lệch/chưa thu: **{s['discrepancy_count']}**",
        f"- Tổng giá trị hoá đơn: **{s['total_invoiced']}** | Đã thanh toán: **{s['total_paid_on_invoices']}** (sai số cho phép: {s['tolerance']})",
        "",
    ]
    if report["discrepancies"]:
        lines += [
            "## Chênh lệch & công nợ",
            "",
            "| Mã HĐ | Đối tác | Giá trị HĐ | Đã trả | Chênh lệch | Trạng thái |",
            "|---|---|---:|---:|---:|---|",
        ]
        for d in report["discrepancies"]:
            lines.append(f"| {d['invoice_id']} | {d['vendor']} | {d['invoiced']} | {d['paid']} | {d['delta']} | {d['status']} |")
        lines.append("")
    if report["unmatched_payments"]:
        lines += ["## Khoản thu/chi chưa khớp mã hoá đơn", ""]
        for u in report["unmatched_payments"]:
            lines.append(f"- `{u['invoice_id']}` — {u['amount']} (ref: {u['ref'] or 'n/a'})")
        lines.append("")
    if report["multiple_payment_invoices"]:
        lines += ["## Hoá đơn thanh toán nhiều lần", ""]
        for k, cnt in report["multiple_payment_invoices"].items():
            lines.append(f"- `{k}`: {cnt} giao dịch")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Reconcile invoice CSV against payment CSV.")
    parser.add_argument("--invoices", required=True, type=Path)
    parser.add_argument("--payments", required=True, type=Path)
    parser.add_argument("--tolerance", default="0")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args(argv)

    report = reconcile(args.invoices, args.payments, tolerance=parse_amount(args.tolerance))
    if args.format == "json":
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(format_markdown(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
