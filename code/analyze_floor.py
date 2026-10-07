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
from statistics import median


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson score interval — behaves sensibly when the rate is near 1.0,
    which is exactly where this measurement lives."""
    if n == 0:
        return (None, None)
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
            if not isinstance(row, dict):
                raise ValueError("every record must be an object")
            if row.get("record") == "manifest":
                if manifest is not None or calls:
                    raise ValueError("one manifest must precede call records")
                if not isinstance(row.get("n_per_prompt"), int) or row["n_per_prompt"] < 1:
                    raise ValueError("manifest requires positive n_per_prompt")
                manifest = row
            elif row.get("record") == "call":
                required = {"band", "prompt_id", "sha256", "latency_s", "exact_match_to_ref", "first_divergent_token"}
                if not required <= row.keys():
                    raise ValueError("call record is missing required fields")
                calls.append(row)
            else:
                raise ValueError("unknown record type")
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
        # The first successful response chooses the reference; it is not an
        # independent comparison against that reference.
        ref_n = max(0, n - 1)
        ref_k = max(0, k - 1)
        lo, hi = wilson(ref_k, ref_n)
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
            "reference_comparisons": ref_n,
            "exact_match_rate": (ref_k / ref_n) if ref_n else None,
            "ci95": [round(lo, 4), round(hi, 4)] if lo is not None else None,
            "modal_match_rate": (k_mode / n) if n else None,
            "modal_ci95": [round(mlo, 4), round(mhi, 4)] if mlo is not None else None,
            "distinct_outputs": len(hashes),
            "median_first_divergence": (
                median(divpos) if divpos else None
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
            "floor_divergence": 1 - k / n if n else None,
            "divergence_ci95": [round(1 - hi, 4), round(1 - lo, 4)] if lo is not None else None,
            "errors": sum(r["errors"] for r in sel),
            "ci95": [round(lo, 4), round(hi, 4)] if lo is not None else None,
            "basis": "modal reference",
        })

    expected = {(p["band"], p["id"]): manifest["n_per_prompt"]
                for p in (manifest or {}).get("prompts", [])}
    counts = Counter((c["band"], c["prompt_id"]) for c in calls)
    complete = counts == expected if expected else None
    return {"manifest": manifest, "per_prompt": rows, "per_band": band_rows,
            "complete": complete,
            "interval_note": "Modal Wilson intervals are nominal descriptive intervals: the modal category is selected from these same data; pooled bands may mix prompt probabilities.",
            "notice": "Mock outputs verify the harness only; no live endpoint or ontology claim is tested."
                      if (manifest or {}).get("adapter", "").lower() == "mock" else None}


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
        ci = "n/a" if r["modal_ci95"] is None else f"[{r['modal_ci95'][0]:.3f},{r['modal_ci95'][1]:.3f}]"
        dv = "-" if r["median_first_divergence"] is None else r["median_first_divergence"]
        print(f"  {r['band']:<11}{r['prompt_id']:<19}{r['n']:>5}{rate:>9}{mrate:>8}"
              f"{ci:>18}{r['distinct_outputs']:>6}{dv:>6}")
    print()
    print("  FLOOR BY BAND (modal reference)")
    for b in s["per_band"]:
        rate = "n/a" if b["floor_exact_match"] is None else f"{b['floor_exact_match']:.4f}"
        ci = "n/a" if b["ci95"] is None else f"[{b['ci95'][0]:.4f}, {b['ci95'][1]:.4f}]"
        divergence = "n/a" if b["floor_divergence"] is None else f"{b['floor_divergence']:.4f}"
        print(f"    {b['band']:<12} match={rate} divergence={divergence} "
              f"nominal 95% CI (match) {ci} n={b['n']} errors={b['errors']}")
    print()
    print("  Report these with any divergence result from Experiments 1-5.")
    print("  Compare divergence with floor_divergence, not floor_exact_match.")
    print("  "+s["interval_note"])
    if s["complete"] is False:
        print("  INCOMPLETE RUN: counts do not match the manifest.")
    if s["notice"]:
        print("  "+s["notice"])
    print()


def main() -> int:
    ap = argparse.ArgumentParser(description="Summarise Study 0 output")
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--json", action="store_true", help="emit JSON instead")
    a = ap.parse_args()

    status = 0
    for p in a.paths:
        path = Path(p)
        if not path.exists():
            print(f"missing: {p}", file=sys.stderr)
            status = 2
            continue
        try:
            manifest, calls = load(path)
        except (OSError, ValueError) as exc:
            print(f"invalid input {p}: {exc}", file=sys.stderr)
            status = 2
            continue
        if manifest is None:
            print(f"missing manifest in {p}", file=sys.stderr)
            status = 2
            continue
        if not calls:
            print(f"no call records in {p}", file=sys.stderr)
            status = 2
            continue
        s = summarise(manifest, calls)
        if s["complete"] is False or not any(r["n"] for r in s["per_prompt"]):
            status = 2
        if a.json:
            print(json.dumps(s, indent=2))
        else:
            print(f"\n=== {path.name} ===")
            render(s)
    return status


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:
        # piping into head/less closes stdout early; not an error
        sys.stderr.close()
        raise SystemExit(0)
