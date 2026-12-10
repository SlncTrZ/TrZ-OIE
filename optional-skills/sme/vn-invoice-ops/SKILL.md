---
name: vn-invoice-ops
description: Extract invoice fields and reconcile ledger discrepancies.
version: 1.0.0
author: Truong Cong Dinh (@SlncTrZ), TrZ-OIE
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [sme, accounting, invoice, reconciliation, vietnamese]
    category: sme
    related_skills: [pdf, microsoft-office, document-to-action-items]
---

# Invoice & Ledger Reconciliation Skill

Extract structured line items from invoices (PDF, CSV, text) and reconcile recorded invoices against bank/payment statements using the bundled deterministic helper script. Does not post entries to accounting software or submit tax filings automatically.

## When to Use

- Monthly or weekly reconciliation between issued/received invoices and bank transfer logs.
- Checking unpaid receivables (`công nợ phải thu`), payables (`phải trả`), duplicates, or amount mismatches.
- Turning raw PDF/image invoices into a clean CSV table for an accountant.

## Prerequisites

- Python 3.11+ available in `terminal` (runs `scripts/reconcile_ledger.py` using stdlib only).
- Invoice and payment CSV exports with at least `id` (or `invoice_no`) and `amount` columns.
- Use `read_file` for CSV/PDF/Office documents or `vision_analyze` for scanned receipts before generating CSV inputs.

## How to Run

Run the bundled helper script via `terminal` from the skill directory:

```python
python scripts/reconcile_ledger.py --invoices invoices.csv --payments payments.csv --tolerance 1000 --format markdown
```

## Quick Reference

| Flag | Default | Purpose |
|---|---|---|
| `--invoices` | required | Path to invoices CSV (`id,vendor,amount,date`) |
| `--payments` | required | Path to bank/payment CSV (`invoice_id,amount,date,ref`) |
| `--tolerance` | `0` | Allowed rounding/transfer-fee difference in VND/currency |
| `--format` | `markdown` | Output format: `markdown` or `json` |

## Procedure

1. **Collect inputs**: Read invoice documents with `read_file` (or `vision_analyze` for scans) and verify extracted totals (`subtotal + VAT == total`).
2. **Normalize CSVs**: Ensure invoice numbers (`SO_HD` / `id`) and numeric amounts (no thousand separators, plain decimal/integer) match across both files.
3. **Run reconciliation**: Execute `scripts/reconcile_ledger.py` via `terminal`. Never compute large multi-row reconciliation sums manually in prose.
4. **Review exceptions**: Inspect `unpaid`, `overpaid`, `underpaid`, `duplicate_payments`, and `unmatched_payments`.
5. **Present report**: Summarize totals, reconciliation rate, and an action list for the accounting team.

## Pitfalls

- Comparing formatted strings like `"1.500.000 đ"` — strip currency symbols and thousand separators cleanly (watch Vietnamese `.` vs US `,` decimal conventions!).
- Treating bank transfer fees as errors — pass `--tolerance 1100` (or your bank fee) when comparing net deposits.

## Verification

- Total invoiced = `matched_total + unpaid_total + discrepancy_delta`.
- Re-run `scripts/reconcile_ledger.py --format json` to confirm counts and zero parse warnings.
