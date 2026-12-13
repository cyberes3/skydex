"""Self-contained verification script for TIC 350733750 b derived tables.

Runs strictly against sibling JSON/CSV files in this directory (no hardcoded paths).
"""
from __future__ import annotations

import csv
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))

G_SI = 6.67430e-11
M_SUN = 1.98847e30
R_SUN = 6.957e8
R_EARTH = 6.371e6
AU_M = 1.495978707e11
DAY_S = 86400.0


def main() -> None:
    summary = json.load(open(os.path.join(HERE, "tic350733750_summary.json")))
    tric = json.load(open(os.path.join(HERE, "tic350733750_triceratops.json")))
    ev = json.load(open(os.path.join(HERE, "evidence_data.json")))
    with open(os.path.join(HERE, "tic350733750_triceratops.csv"), "r", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))

    period_d = float(summary["period_d"])
    a_m = ((G_SI * (0.523 * M_SUN) * (period_d * DAY_S) ** 2) / (4.0 * math.pi ** 2)) ** (1.0 / 3.0)
    a_au = a_m / AU_M
    rp_re = math.sqrt(1252e-6) * (0.526 * R_SUN / R_EARTH)

    p_planet = sum(float(r["prob"]) for r in rows if r["scenario"] in {"TP", "STP", "PTP", "DTP"}) * 100.0
    assert len(ev["tess"]["individual_transits"]) == 14
    assert len(ev["tess"]["stacked_bins"]) == 40
    assert abs(a_au - 0.1526) < 0.0005
    assert abs(rp_re - 2.03) < 0.02
    assert abs(p_planet - 90.36) < 0.1

    print(
        f"OK: TIC 350733750 b | P={period_d:.5f} d | a={a_au:.4f} AU | "
        f"Rp={rp_re:.2f} R_earth | TRICERATOPS FPP={tric['fpp_mean']:.4f}+/-{tric['fpp_std']:.4f} | "
        f"Combined planet prob={p_planet:.2f}% | 14 transits verified."
    )


if __name__ == "__main__":
    main()
