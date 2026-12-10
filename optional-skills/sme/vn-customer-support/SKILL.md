---
name: vn-customer-support
description: Triage customer inquiries and draft policy-backed replies.
version: 1.0.0
author: Truong Cong Dinh (@SlncTrZ), TrZ-OIE
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [sme, customer-support, cskh, vietnamese, triage]
    category: sme
    related_skills: [document-to-action-items, meeting-action-items]
---

# Customer Support Triage Skill

Classify incoming customer messages, verify answers against your company's internal policy documents, and produce ready-to-send Vietnamese or English replies with escalation notes when human approval is needed. Does not send external messages or issue refunds automatically unless the operator confirms.

## When to Use

- Incoming support tickets, Zalo/Facebook/Telegram messages, or support emails need triage and drafting.
- A customer asks about pricing, warranty, return policy, invoice delivery, or SLA timelines.
- The support team wants consistent, polite Vietnamese (`Anh/Chị` or `Quý khách`) responses backed by real policy files.

## Prerequisites

- Policy, FAQ, and SLA files stored in a readable folder (Markdown, PDF, or text) accessible via `read_file` and `search_files`.
- Optional: `messaging` toolset enabled if replying via gateway after operator review.

## How to Run

1. Locate the company policy folder with `search_files`.
2. Read the matching policy file with `read_file`.
3. Output the structured triage block + draft reply below.

## Quick Reference

| Severity | Criteria | Action |
|---|---|---|
| `P1 - Urgent` | Service down, payment failure, data exposure, legal threat | Draft holding reply, flag owner immediately |
| `P2 - High` | Delayed order, billing discrepancy, blocked user | Draft resolution with SLA deadline, request confirmation |
| `P3 - Normal` | How-to, pricing inquiry, schedule change | Draft complete answer citing policy section |

## Procedure

1. **Extract facts**: Identify customer name, order/invoice ID, channel, core question, and sentiment.
2. **Verify policy**: Run `search_files` in the workspace knowledge directory and `read_file` on the exact policy page. Never invent prices, discount terms, or refund windows.
3. **Classify**: Assign `category` (`billing`, `technical`, `order`, `complaint`, `sales`) and `severity` (`P1` / `P2` / `P3`).
4. **Draft reply**:
   - Greet politely (`Chào Anh/Chị <Tên>,` or `Kính gửi Quý khách,`).
   - Acknowledge the exact issue in 1 sentence.
   - State the verified answer or concrete next step with timeline.
   - Keep tone calm, concise, and free of defensive language.
5. **Escalation check**: If refund, contract exception, or `P1` applies, append `## Cần phê duyệt nội bộ` listing what the manager must confirm before sending.

## Pitfalls

- Guessing warranty or refund terms when the policy file is missing — always state `[Cần kiểm tra lại chính sách: <mục>]`.
- Sending sensitive internal notes to the customer — keep internal analysis strictly separated from `## Tin nhắn gửi khách`.

## Verification

- Every policy claim in the draft matches a file read via `read_file`.
- Output contains three sections: `## Phân loại`, `## Tin nhắn gửi khách`, and `## Bước tiếp theo nội bộ`.
