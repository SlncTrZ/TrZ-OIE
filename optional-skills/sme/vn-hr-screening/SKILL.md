---
name: vn-hr-screening
description: Screen candidate resumes against rubrics and checklists.
version: 1.0.0
author: Truong Cong Dinh (@SlncTrZ), TrZ-OIE
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [sme, hr, recruiting, onboarding, vietnamese]
    category: sme
    related_skills: [pdf, document-to-action-items]
---

# HR Screening & Onboarding Skill

Evaluate candidate resumes against a structured job description rubric, generate targeted interview questions, and produce a new-hire onboarding checklist. Never makes autonomous hiring/rejection decisions or exposes raw personal data outside the workspace.

## When to Use

- Reviewing a batch of PDF/Markdown CVs for an SME hiring round.
- Preparing role-specific technical and behavioral interview questions.
- Generating a 30-day onboarding checklist for an accepted candidate.

## Prerequisites

- Job description file and candidate CV files readable via `read_file` or `search_files`.

## How to Run

1. Read the job description with `read_file` and extract `must-have` vs `nice-to-have` criteria.
2. Read each candidate CV with `read_file` (one candidate at a time for clean evaluation).
3. Produce the scorecard, gaps, and interview questions below.

## Quick Reference

| Decision Tier | Condition |
|---|---|
| `Phù hợp cao (Mời phỏng vấn)` | Meets 100% must-have + ≥ 50% nice-to-have |
| `Cân nhắc (Trao đổi ngắn)` | Missing 1 non-critical must-have, strong adjacent proof |
| `Chưa phù hợp` | Missing core must-have requirements |

## Procedure

1. **Build rubric first**: List `must-have` (max 5) and `nice-to-have` (max 5) criteria before reading any CV so scoring stays consistent across candidates.
2. **Evidence-based scoring**: For each criterion, quote concrete evidence from the CV (`[Trang/Mục]`) or mark `Không thấy bằng chứng`. Never infer unstated skills.
3. **Interview guide**: Draft 3–5 targeted questions probing the exact gaps or claims that need verification.
4. **Onboarding mode** (when requested after offer): Output a Week 1 / Week 2 / Month 1 checklist covering accounts, access, tools, mentor, and first-month deliverables.

## Pitfalls

- Scoring based on school names, age, gender, or personal traits instead of job criteria.
- Summarizing 20 CVs from memory without reading each file via `read_file`.

## Verification

- Every score row cites evidence or explicitly notes missing evidence.
- Sensitive PII (phone, ID number, home address) is omitted from comparison summaries.
