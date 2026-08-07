#!/usr/bin/env python3
"""
Analyse Study 0 output and report the nondeterminism floor.

Reports, per prompt and per length band: exact-match rate against the first
successful response, a Wilson score interval, the number of distinct outputs
observed, and the distribution of first-divergence positions.

The headline number is the exact-match rate. Protocol §5.3: all later
divergence outcomes are expressed relative to it, and a divergence rate counts
as evidence only insofar as it exceeds the floor for that provider and band.

Usage:
    python analyze_floor.py ../results/floor_mock.jsonl
    python analyze_floor.py ../results/*.jsonl --json
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson score interval — behaves sensibly when the rate is near 1.0,
    which is exactly where this measurement lives."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, centre - half), min(1.0, centre + half))


def load(path: Path):
    manifest, calls = None, []
    with path.open() as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            row = json.loads(line)
            if row.get("record") == "manifest":
                manifest = row
            elif row.get("record") == "call":
                calls.append(row)
    return manifest, calls


def summarise(manifest, calls):
    by_prompt = defaultdict(list)
    for c in calls:
        by_prompt[(c["band"], c["prompt_id"])].append(c)

    rows = []
    for (band, pid), cs in sorted(by_prompt.items()):
        ok = [c for c in cs if not c.get("error")]
        n = len(ok)
        k = sum(1 for c in ok if c.get("exact_match_to_ref"))
        lo, hi = wilson(k, n)
        # The collection-time reference is simply the first successful
        # response, which may itself be the outlier. The modal hash is the
        # more robust reference, so both are reported; a large gap between
        # them means the first call diverged and the first-reference rate
        # understates the floor.
        hashes = Counter(c["sha256"] for c in ok)
        k_mode = hashes.most_common(1)[0][1] if hashes else 0
        mlo, mhi = wilson(k_mode, n)
        divpos = [c["first_divergent_token"] for c in ok
                  if c.get("first_divergent_token") not in (None, -1)]
        rows.append({
            "band": band,
            "prompt_id": pid,
            "n": n,
            "errors": len(cs) - n,
            "exact_match_rate": (k / n) if n else None,
            "ci95": [round(lo, 4), round(hi, 4)],
            "modal_match_rate": (k_mode / n) if n else None,
            "modal_ci95": [round(mlo, 4), round(mhi, 4)],
            "distinct_outputs": len(hashes),
            "median_first_divergence": (
                sorted(divpos)[len(divpos) // 2] if divpos else None
            ),
            "mean_latency_s": (
                round(sum(c["latency_s"] for c in ok) / n, 3) if n else None
            ),
        })

    band_rows = []
    for band in sorted({r["band"] for r in rows}):
        sel = [r for r in rows if r["band"] == band]
        n = sum(r["n"] for r in sel)
        k = sum(int(round(r["modal_match_rate"] * r["n"]))
                for r in sel if r["modal_match_rate"] is not None)
        lo, hi = wilson(k, n)
        band_rows.append({
            "band": band, "n": n,
            "floor_exact_match": (k / n) if n else None,
            "ci95": [round(lo, 4), round(hi, 4)],
            "basis": "modal reference",
        })

    return {"manifest": manifest, "per_prompt": rows, "per_band": band_rows}


def render(s):
    m = s["manifest"] or {}
    print()
    print(f"  model      {m.get('model_label', '?')}")
    print(f"  adapter    {m.get('adapter', '?')}")
    print(f"  started    {m.get('started_utc', '?')}")
    if m.get("note"):
        print(f"  note       {m['note']}")
    print()
    print(f"  {'band':<11}{'prompt':<19}{'n':>5}{'1st-ref':>9}{'modal':>8}"
          f"{'95% CI (modal)':>18}{'uniq':>6}{'div@':>6}")
    print("  " + "-" * 82)
    for r in s["per_prompt"]:
        rate = "n/a" if r["exact_match_rate"] is None else f"{r['exact_match_rate']:.3f}"
        mrate = "n/a" if r["modal_match_rate"] is None else f"{r['modal_match_rate']:.3f}"
        ci = f"[{r['modal_ci95'][0]:.3f},{r['modal_ci95'][1]:.3f}]"
        dv = "-" if r["median_first_divergence"] is None else r["median_first_divergence"]
        print(f"  {r['band']:<11}{r['prompt_id']:<19}{r['n']:>5}{rate:>9}{mrate:>8}"
              f"{ci:>18}{r['distinct_outputs']:>6}{dv:>6}")
    print()
    print("  FLOOR BY BAND (modal reference)")
    for b in s["per_band"]:
        rate = "n/a" if b["floor_exact_match"] is None else f"{b['floor_exact_match']:.4f}"
        print(f"    {b['band']:<12} {rate}   "
              f"95% CI [{b['ci95'][0]:.4f}, {b['ci95'][1]:.4f}]   n={b['n']}")
    print()
    print("  Report these with any divergence result from Experiments 1-5.")
    print("  A divergence rate is evidence only above the floor for its band.")
    print()


def main() -> int:
    ap = argparse.ArgumentParser(description="Summarise Study 0 output")
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--json", action="store_true", help="emit JSON instead")
    a = ap.parse_args()

    for p in a.paths:
        path = Path(p)
        if not path.exists():
            print(f"missing: {p}", file=sys.stderr)
            continue
        manifest, calls = load(path)
        if not calls:
            print(f"no call records in {p}", file=sys.stderr)
            continue
        s = summarise(manifest, calls)
        if a.json:
            print(json.dumps(s, indent=2))
        else:
            print(f"\n=== {path.name} ===")
            render(s)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:
        # piping into head/less closes stdout early; not an error
        sys.stderr.close()
        raise SystemExit(0)
