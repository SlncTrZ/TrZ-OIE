---
name: vn-daily-ops-brief
description: Compile daily or weekly team ops and deadline summaries.
version: 1.0.0
author: Truong Cong Dinh (@SlncTrZ), TrZ-OIE
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [sme, operations, reporting, productivity, vietnamese]
    category: sme
    related_skills: [weekly-review-planning, meeting-action-items, document-to-action-items]
---

# Daily & Weekly Ops Brief Skill

Aggregate task logs, meeting notes, and open deadlines into a concise Vietnamese executive brief suited for morning standups, founder check-ins, or scheduled `cronjob` delivery. Does not modify source files or close tickets automatically.

## When to Use

- Summarizing yesterday's completed work, today's priorities, and overdue blockers for a team or founder.
- Running a recurring morning or Friday afternoon `cronjob` summary to Telegram, Slack, or Email.
- Organizing personal weekly goals and overdue tasks.

## Prerequisites

- Workspace notes, task Markdown/CSV files, or meeting logs readable via `search_files` and `read_file`.

## How to Run

1. Discover recent task/note files with `search_files` (`target='files'`).
2. Read relevant logs with `read_file`.
3. Output the brief in the fixed 4-part structure below (keep under 350 words for messaging channels).

## Quick Reference

| Section | Focus | Max Items |
|---|---|---|
| `1. Hoàn thành` | Closed deliverables with owner | 5 |
| `2. Trễ hạn / Rủi ro` | Blockers needing decision today | 5 |
| `3. Việc hôm nay` | Top priorities with deadline | 5 |
| `4. Quyết định cần Anh/Chị duyệt` | Explicit approvals needed | 3 |

## Procedure

1. **Gather state**: Use `search_files` to locate recent notes, task trackers, or `todo` items. Read them with `read_file`.
2. **Rank by urgency**: Surface overdue items and revenue/customer blockers at the top; move routine updates down.
3. **Deduplicate**: Merge duplicate mentions of the same task across meeting notes and logs.
4. **Format for channel**: Keep lines short, avoid wide Markdown tables on Telegram/Zalo, and include `[Owner - Hạn]` on every action item.

## Pitfalls

- Reporting "đang làm" without naming an owner or next concrete milestone.
- Including stale completed tasks from previous weeks in today's summary.

## Verification

- Every action item and blocker names a source file and owner.
- Brief fits cleanly in one screen (< 2,000 chars for chat gateways).
