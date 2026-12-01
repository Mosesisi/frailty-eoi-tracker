# Frailty EOI Tracker

A demo of how a national expression of interest (EOI) selection process
can be run transparently: submissions captured, checked, scored against
agreed weights, and reported on one page — with a clear reserve list.

> **Synthetic demo data — not real NHS figures.** The programme described
> below is real work from my NHS England role. Every submission, site,
> region name and score in the dataset is invented for demonstration.
> Regions are labelled "Region A"–"Region G" and submitting bodies
> "ICB-01"–"ICB-33"; no real organisation is named.

## The real work behind this demo

In May–June 2025, I coordinated the national EOI for the NHS Frailty
Site Collaborative: 33 Integrated Care Boards across all 7 NHS regions,
run under a one-month deadline, with 7 pilot sites selected within a
14-day evaluation period. Submissions were captured through Microsoft
Forms, stored in SharePoint and tracked in Excel, and panel-ready
documentation was produced for NHS Directors.

## What is in this repo

| File | What it is |
|---|---|
| `data/icb_submissions_synthetic.csv` | 33 fictional submissions: region, completeness, governance and readiness scores, total score, status |
| `scripts/score_submissions.py` | Recomputes every total score, checks for incomplete submissions and mismatches, prints a summary by region and status |
| `summary.md` | One-page summary of the demo selection, ready for a panel |

## How scoring worked

Weights were agreed before submissions were opened:

```
total = 0.30 × completeness + 0.35 × governance + 0.35 × readiness
```

Selection rule in this demo: the highest-scoring submission in each of
the 7 regions is selected — 7 pilot sites, one per region. The next 7
highest-scoring submissions form the reserve (shortlisted) list.

## Demo results (synthetic data)

- 33 submissions across 7 regions; 7 selected, 7 shortlisted, 19 not selected
- 0 incomplete submissions; 0 score mismatches on recomputation
- Selected scores range from 81.9 to 93.9

Run the check yourself:

```bash
python scripts/score_submissions.py
```

## Skills demonstrated

- Programme coordination under a hard deadline
- Data capture and tracking design (Microsoft Forms, SharePoint, Excel)
- Transparent, auditable scoring and governance
- Panel-ready reporting: one page, no jargon

## Licence

MIT — see `LICENSE`.
