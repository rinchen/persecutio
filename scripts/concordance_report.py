#!/usr/bin/env python3
"""Publish cross-source agreement statistics for country severity.

This is descriptive evidence, not a pass/fail gate. It compares the curated
severity band and the Open Doors score against independent measurements
(Freedom House, V-Dem, USCIRF, OHCHR) for countries where both values exist.

Usage:
    python3 scripts/concordance_report.py
    python3 scripts/concordance_report.py --out data/validation/concordance.json
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_IN = ROOT / "data" / "countries.yml"
DEFAULT_OUT = ROOT / "data" / "validation" / "concordance.json"

# Curated bands, ordered from most to least severe.
BAND_RANK = {
    "extreme": 5.0,
    "very high": 4.0,
    "high": 3.0,
    "moderate/high": 2.5,
    "moderate": 2.0,
    "low": 1.0,
}


def _as_float(value) -> float | None:
    if value is None or isinstance(value, bool):
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _rank(values: list[float]) -> list[float]:
    """Average ranks for ties (1-based)."""
    order = sorted(range(len(values)), key=lambda i: values[i])
    ranks = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        average = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = average
        i = j + 1
    return ranks


def spearman(pairs: list[tuple[float, float]]) -> float | None:
    """Spearman rank correlation; None when undefined (n < 3 or no variance)."""
    if len(pairs) < 3:
        return None
    xs = _rank([p[0] for p in pairs])
    ys = _rank([p[1] for p in pairs])
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den_x = sum((x - mx) ** 2 for x in xs) ** 0.5
    den_y = sum((y - my) ** 2 for y in ys) ** 0.5
    if den_x == 0 or den_y == 0:
        return None
    return num / (den_x * den_y)


def _country_rows(data: dict) -> list[dict]:
    return [c for c in (data.get("countries") or []) if isinstance(c, dict)]


def build_report(data: dict) -> dict:
    countries = _country_rows(data)
    metrics: list[dict] = []

    def add(metric_id: str, description: str, expected: str, extractor, note: str | None = None) -> None:
        pairs: list[tuple[float, float]] = []
        for c in countries:
            pair = extractor(c)
            if pair is None:
                continue
            a, b = pair
            if a is None or b is None:
                continue
            pairs.append((a, b))
        rho = spearman(pairs)
        metric = {
            "id": metric_id,
            "description": description,
            "expectedDirection": expected,
            "n": len(pairs),
            "spearman": None if rho is None else round(rho, 3),
        }
        if note:
            metric["note"] = note
        metrics.append(metric)

    def meta(c: dict) -> dict:
        return c.get("metadata") or {}

    def od_score(c: dict) -> float | None:
        return _as_float(meta(c).get("opendoors_score"))

    def fh_total(c: dict) -> float | None:
        pr = _as_float(meta(c).get("freedom_house_pr"))
        cl = _as_float(meta(c).get("freedom_house_cl"))
        if pr is None or cl is None:
            return None
        return pr + cl

    def vdem_for(c: dict) -> float | None:
        return _as_float(meta(c).get("vdem_freedom_of_religion"))

    def ohchr_count(c: dict) -> float | None:
        return _as_float(meta(c).get("ohchr_recommendation_count"))

    def cpc(c: dict) -> float | None:
        designation = str(meta(c).get("uscirf_designation") or "")
        return 1.0 if "CPC" in designation.upper() else 0.0

    def band(c: dict) -> float | None:
        return BAND_RANK.get(str(c.get("persecution_level") or "").strip().lower())

    add(
        "band_vs_opendoors_score",
        "Curated severity band vs Open Doors score",
        "positive",
        lambda c: (band(c), od_score(c)),
    )
    add(
        "opendoors_vs_freedomhouse",
        "Open Doors score vs Freedom House PR+CL total",
        "positive",
        lambda c: (od_score(c), fh_total(c)),
    )
    add(
        "opendoors_vs_vdem",
        "Open Doors score vs V-Dem freedom of religion (higher = more freedom)",
        "negative",
        lambda c: (od_score(c), vdem_for(c)),
    )
    add(
        "opendoors_vs_ohchr",
        "Open Doors score vs OHCHR recommendation count",
        "positive",
        lambda c: (od_score(c), ohchr_count(c)),
        note=(
            "OHCHR recommendation counts track review cycles and reporting volume, "
            "not persecution severity. An inverse result is a reporting artifact, "
            "not evidence of lower harm."
        ),
    )
    add(
        "opendoors_vs_uscirf_cpc",
        "Open Doors score vs USCIRF Country of Particular Concern designation (1/0)",
        "positive",
        lambda c: (od_score(c), cpc(c)),
    )

    return {
        "generatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "inputs": "data/countries.yml",
        "method": "Spearman rank correlation with average ranks for ties",
        "metricCount": len(metrics),
        "metrics": metrics,
        "notes": [
            "Descriptive only: these are not thresholds and do not gate publish.",
            "Overlap varies by source; n is the number of countries with both values.",
            "Independent measurement here means a different provider, not a third-party audit.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--in", dest="in_path", type=Path, default=DEFAULT_IN)
    parser.add_argument("--out", dest="out_path", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()

    data = yaml.safe_load(args.in_path.read_text(encoding="utf-8")) or {}
    report = build_report(data)
    args.out_path.parent.mkdir(parents=True, exist_ok=True)
    args.out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    for m in report["metrics"]:
        rho = "n/a" if m["spearman"] is None else f"{m['spearman']:+.3f}"
        print(f"{m['id']}: n={m['n']} rho={rho} (expected {m['expectedDirection']})")
    print("wrote", args.out_path.relative_to(ROOT))


if __name__ == "__main__":
    main()
