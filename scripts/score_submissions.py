"""Score and check the synthetic Frailty EOI submissions.

Reads data/icb_submissions_synthetic.csv, recomputes each total score
from its three components, checks the file for completeness problems,
and prints a summary by region and by status.

Scoring (weights agreed before submissions were opened):
  total = 0.30 * completeness + 0.35 * governance + 0.35 * readiness

Selection rule used in this demo: the highest-scoring submission in
each of the 7 regions is selected — 7 pilot sites, one per region.
The next 7 highest-scoring submissions form the reserve (shortlisted)
list. All data is synthetic demo data — not real NHS figures.

Run from the repo root:  python scripts/score_submissions.py
"""
import csv
from collections import Counter, defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "icb_submissions_synthetic.csv"


def main():
    with open(DATA, newline="") as f:
        rows = list(csv.DictReader(f))

    print(f"Submissions checked: {len(rows)}")
    print(f"Regions: {sorted({r['region'] for r in rows})}")
    print()

    # 1. Completeness check — every submission must have all scores
    incomplete = [r for r in rows if not all(r[k] for k in
                  ("completeness_pct", "governance_score", "readiness_score"))]
    print(f"Incomplete submissions (missing a score): {len(incomplete)}")

    # 2. Recompute totals and flag any mismatch
    mismatches = []
    for r in rows:
        expected = round(0.30 * int(r["completeness_pct"])
                         + 0.35 * int(r["governance_score"])
                         + 0.35 * int(r["readiness_score"]), 1)
        if abs(expected - float(r["total_score"])) > 0.05:
            mismatches.append(r["submission_id"])
    print(f"Score mismatches on recomputation: {len(mismatches)} {mismatches}")
    print()

    # 3. Summary by status and by region
    print("By status:", dict(Counter(r["status"] for r in rows)))
    by_region = defaultdict(list)
    for r in rows:
        by_region[r["region"]].append(r)
    print()
    print(f"{'Region':<10}{'Submissions':<13}{'Selected':<10}{'Top score':<10}")
    for region in sorted(by_region):
        group = by_region[region]
        selected = [r for r in group if r["status"] == "Selected"]
        print(f"{region:<10}{len(group):<13}{len(selected):<10}"
              f"{max(float(r['total_score']) for r in group):<10}")
    print()
    print("Selected pilot sites (one per region):")
    for r in sorted((r for r in rows if r["status"] == "Selected"),
                    key=lambda r: r["region"]):
        print(f"  {r['submission_id']}  {r['region']:<10} {r['site_name']:<14} "
              f"score {r['total_score']}")
    print()
    print("Reserve list (shortlisted, next highest scores):")
    for r in sorted((r for r in rows if r["status"] == "Shortlisted"),
                    key=lambda r: float(r["total_score"]), reverse=True):
        print(f"  {r['submission_id']}  {r['region']:<10} score {r['total_score']}")


if __name__ == "__main__":
    main()
