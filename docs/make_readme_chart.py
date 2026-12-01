#!/usr/bin/env python3
"""Draw the README key-result chart from the frozen forecast-selection results.

Reads revisions/2026-09-20-selection/results/study.json only. Nothing is refitted.
Run from the repository root: python3 docs/make_readme_chart.py
"""
from pathlib import Path
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
STUDY = ROOT / "revisions/2026-09-20-selection/results/study.json"
OUT = ROOT / "docs/img/selector_gains.png"

D = json.loads(STUDY.read_text())
POLICIES = ["endpoint", "path", "contrasts", "economic", "zero"]
LABELS = {
    "endpoint": "Final-price MSE",
    "path": "Full-path MSE",
    "contrasts": "Demeaned-path MSE",
    "economic": "Economic (mean gain)",
    "zero": "No-signal baseline",
}
COHORTS = [("transfer", "SOL, BNB, XRP (primary)", "#245c80"), ("development", "BTC, ETH (inspected earlier)", "#b76532")]


def row(policy, cohort):
    return next(
        x for x in D["summary"]
        if x["policy"] == policy and x["cohort"] == cohort and x["eta"] == 2 and x["risk"] == 1
    )


plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                     "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
for k, (cohort, label, colour) in enumerate(COHORTS):
    for i, p in enumerate(POLICIES):
        r = row(p, cohort)
        y = i + (k - 0.5) * 0.3
        lo, hi = r["ci95"]
        ax.errorbar(r["mean_gain"], y, xerr=[[r["mean_gain"] - lo], [hi - r["mean_gain"]]],
                    fmt="o", color=colour, capsize=3, ms=5, label=label if i == 0 else None)
ax.set_yticks(range(len(POLICIES)), [LABELS[p] for p in POLICIES])
ax.invert_yaxis()
ax.axvline(0, color="#888888", lw=0.9)
ax.grid(axis="x", alpha=0.2)
ax.set_xlabel("Mean objective gain against the no-signal baseline (bps), 95% block-bootstrap interval")
ax.set_title("Forecast selectors, primary costs (eta = 2, r = 1), Mar to Aug 2026")
ax.legend(frameon=False, loc="lower left")
OUT.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT, dpi=150, bbox_inches="tight", facecolor="white")
print(f"wrote {OUT.relative_to(ROOT)}")

# Print the figures quoted in the README so they can be checked against this file.
for cohort, _, _ in COHORTS:
    for p in POLICIES + ["economic_minus_endpoint", "economic_minus_path", "economic_minus_contrasts"]:
        r = row(p, cohort)
        print(cohort, p, round(r["mean_gain"], 7), [round(v, 7) for v in r["ci95"]], r["episodes"])
T = [w for w in D["windows"] if w["eta"] == 2 and w["risk"] == 1 and w["symbol"] in {"SOLUSDT", "BNBUSDT", "XRPUSDT"}]
nonzero = [w for w in T if w["chosen"]["economic"] != "zero"]
print("transfer cells:", len(T), "economic chose zero:", len(T) - len(nonzero),
      "nonzero cells losing to baseline:", sum(w["gains"]["economic"] < 0 for w in nonzero), "of", len(nonzero))
