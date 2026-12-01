# Frailty EOI — One-Page Summary (Demo)

> **Synthetic demo data — not real NHS figures.** The programme facts in
> the first paragraph describe real work; every number in the tables below
> comes from the invented dataset in `data/icb_submissions_synthetic.csv`.

## The programme (real context)

In May–June 2025 I coordinated a national expression of interest (EOI) for
the NHS Frailty Site Collaborative: 33 Integrated Care Boards across all
7 NHS regions, run under a one-month deadline, with 7 pilot sites selected
within a 14-day evaluation period. Submissions were captured through
Microsoft Forms, stored in SharePoint, and tracked in Excel, with
panel-ready documentation produced for NHS Directors.

## The demo (synthetic data)

| | Count |
|---|---|
| Submissions received | 33 |
| Regions covered | 7 |
| Pilot sites selected | 7 (one per region) |
| Reserve list (shortlisted) | 7 |
| Not selected | 19 |
| Incomplete submissions | 0 |
| Score mismatches on recomputation | 0 |

### Selected sites (highest score in each region)

| Submission | Region | Total score |
|---|---|---|
| SUB-15 | Region A | 90.8 |
| SUB-16 | Region B | 81.9 |
| SUB-17 | Region C | 87.7 |
| SUB-32 | Region D | 89.4 |
| SUB-26 | Region E | 93.9 |
| SUB-27 | Region F | 84.6 |
| SUB-28 | Region G | 89.3 |

### How scoring worked

Total score = 30% submission completeness + 35% governance + 35% readiness.
Weights were agreed before submissions were opened, scores were
recomputed independently by `scripts/score_submissions.py`, and the
reserve list is the next 7 highest-scoring submissions overall.

## What this demonstrates

- Running a high-volume, deadline-driven national selection process
- Designing a data capture and tracking system (Forms → SharePoint → Excel)
- Transparent, auditable scoring with a clear reserve list
- Reporting that a panel can actually use: one page, no jargon
