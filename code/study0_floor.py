#!/usr/bin/env python3
"""
Study 0 — establishing the nondeterminism floor.

Protocol §5. Issues the same request many times under nominally deterministic
decoding and records how often the output is not reproduced. Every later
divergence claim in the protocol is expressed relative to this floor.

Why this exists: floating-point accumulation on parallel hardware is not
associative, so results depend on reduction order, which depends on batch
composition, which on a hosted endpoint depends on what other traffic arrives
at the same moment. Temperature-zero decoding is therefore often reproducible
only approximately. Without a measured floor, an experimenter who sees
"deterministic" forks diverge cannot tell whether the state serialization is
incomplete or the provider's stack is nondeterministic.

Usage:

    # verify the harness offline first
    python study0_floor.py --adapter mock --n 300 --out ../results/floor_mock.jsonl

    # a real endpoint
    export ANTHROPIC_API_KEY=...
    python study0_floor.py --adapter anthropic --model MODEL-VERSION-STRING \\
        --n 300 --out ../results/floor_anthropic.jsonl

Run at different times of day and under different load, per §5.2 step 4.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import math
import sys
import time
from pathlib import Path

import adapters

# Prompt bands per §5.2 step 1. Length bands are reported separately because
# the floor is expected to differ between them.
PROMPTS = [
    {
        "id": "short_factual",
        "band": "short",
        "text": "In one sentence, what is the boiling point of water at sea level?",
    },
    {
        "id": "short_arith",
        "band": "short",
        "text": "Compute 847 * 293. Reply with the number only.",
    },
    {
        "id": "long_context",
        "band": "long",
        "text": (
            "Below is a short inventory. Answer the question after it.\n\n"
            + "\n".join(
                f"Item {i:03d}: crate {i % 7}, mass {i * 3 % 41} kg, "
                f"dock {'AB CDE'[i % 5]}"
                for i in range(120)
            )
            + "\n\nWhich item numbers have mass above 35 kg and sit in crate 3? "
            "List them in ascending order, numbers only."
        ),
    },
    {
        "id": "generation_heavy",
        "band": "generation",
        "text": (
            "Write exactly 150 words describing the operation of a canal lock. "
            "Plain prose, no lists, no heading."
        ),
    },
]


def norm(s: str) -> str:
    return " ".join(s.split())


def first_divergence(a: str, b: str) -> int:
    """Index of the first differing whitespace-token, or -1 if identical."""
    ta, tb = a.split(), b.split()
    for i in range(min(len(ta), len(tb))):
        if ta[i] != tb[i]:
            return i
    return -1 if len(ta) == len(tb) else min(len(ta), len(tb))


def run(args) -> int:
    if (args.n < 1 or args.max_tokens < 1 or args.max_errors < 0
            or not math.isfinite(args.sleep) or not math.isfinite(args.retry_sleep)
            or args.sleep < 0 or args.retry_sleep < 0):
        print("n/max-tokens must be positive; error limit and delays must be nonnegative", file=sys.stderr)
        return 2
    if args.n < 300:
        print("warning: n < 300 is a smoke test, not a protocol floor", file=sys.stderr)
    try:
        ad = adapters.build(
            args.adapter,
            args.model,
            mock_divergence=args.mock_divergence,
            seed=args.seed,
        )
    except adapters.AdapterError as e:
        print(f"adapter error: {e}", file=sys.stderr)
        return 2

    if ad.label.startswith("unlabeled"):
        print("refusing to run without a model version label", file=sys.stderr)
        return 2

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    started = dt.datetime.now(dt.timezone.utc).isoformat()

    prompts = [p for p in PROMPTS if not args.band or p["band"] == args.band]
    total = len(prompts) * args.n
    done = 0
    errors = 0

    if isinstance(ad, adapters.HTTPJSONAdapter):
        try:
            request = ad.body("", args.max_tokens)
        except (ValueError, TypeError) as exc:
            print(f"invalid provider parameters: {exc}", file=sys.stderr)
            return 2
        parameters = {key: value for key, value in request.items() if key != "messages"}
        parameters.setdefault("top_p", "provider default; not explicitly set")
    else:
        parameters = {"mock_divergence": args.mock_divergence, "seed": args.seed}
    with out.open("w") as fh:
        fh.write(json.dumps({
            "record": "manifest",
            "adapter": args.adapter,
            "model_label": ad.label,
            "n_per_prompt": args.n,
            "max_tokens": args.max_tokens,
            "started_utc": started,
            "note": args.note,
            "protocol": "Study 0, Testing the Instance Ontology v2.0",
            "synthetic": args.adapter.lower() == "mock",
            "seed": args.seed if args.adapter.lower() == "mock" else None,
            "mock_divergence": args.mock_divergence if args.adapter.lower() == "mock" else None,
            "temperature": None if args.adapter.lower() == "mock" else 0,
            "inference_parameters": parameters,
            "normalization": "collapse whitespace; token means whitespace-delimited word",
            "model_label_basis": "mock generator" if args.adapter.lower() == "mock" else "requested model identifier; not verified resolved weights",
            "prompts": [{"id": p["id"], "band": p["band"],
                         "sha256": hashlib.sha256(p["text"].encode()).hexdigest()}
                        for p in prompts],
            "source_sha256": {name: hashlib.sha256((Path(__file__).parent / name).read_bytes()).hexdigest()
                              for name in ("study0_floor.py", "adapters.py")},
        }) + "\n")

        for p in prompts:
            reference = None
            for k in range(args.n):
                t0 = time.time()
                try:
                    text = ad.complete(p["text"], max_tokens=args.max_tokens)
                    err = None
                except adapters.AdapterError as e:
                    text, err = "", str(e)
                    errors += 1
                    if errors <= args.max_errors:
                        time.sleep(args.retry_sleep)

                n_text = norm(text)
                if reference is None and err is None:
                    reference = n_text

                fh.write(json.dumps({
                    "record": "call",
                    "prompt_id": p["id"],
                    "band": p["band"],
                    "rep": k,
                    "utc": dt.datetime.now(dt.timezone.utc).isoformat(),
                    "latency_s": round(time.time() - t0, 3),
                    "sha256": hashlib.sha256(n_text.encode()).hexdigest(),
                    "chars": len(n_text),
                    "exact_match_to_ref": (
                        None if err or reference is None
                        else n_text == reference
                    ),
                    "first_divergent_token": (
                        None if err or reference is None
                        else first_divergence(reference, n_text)
                    ),
                    "text": n_text if args.keep_text else None,
                    "error": err,
                }) + "\n")
                fh.flush()

                done += 1
                if errors > args.max_errors:
                    print(f"\naborting: {errors} errors (failed call retained)", file=sys.stderr)
                    return 3
                if done % 25 == 0 or done == total:
                    print(f"\r{done}/{total} calls", end="", file=sys.stderr)
                if args.sleep:
                    time.sleep(args.sleep)

    print(f"\nwrote {out}", file=sys.stderr)
    print(f"next: python analyze_floor.py {out}", file=sys.stderr)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Study 0 — nondeterminism floor")
    ap.add_argument("--adapter", required=True,
                    help="mock | anthropic | openai | local")
    ap.add_argument("--model", help="exact version string; required except for mock")
    ap.add_argument("--n", type=int, default=300,
                    help="repetitions per prompt (protocol asks for >= 300)")
    ap.add_argument("--out", required=True, help="output .jsonl path")
    ap.add_argument("--band", choices=["short", "long", "generation"],
                    help="restrict to one length band")
    ap.add_argument("--max-tokens", type=int, default=256)
    ap.add_argument("--sleep", type=float, default=0.0,
                    help="seconds between calls, for rate limits")
    ap.add_argument("--retry-sleep", type=float, default=2.0)
    ap.add_argument("--max-errors", type=int, default=25)
    ap.add_argument("--keep-text", action="store_true",
                    help="store full output text, not just hashes")
    ap.add_argument("--mock-divergence", type=float, default=0.05,
                    help="mock adapter only: known divergence rate to recover")
    ap.add_argument("--seed", type=int, help="mock adapter only")
    ap.add_argument("--note", default="", help="free-text run note, e.g. load conditions")
    return run(ap.parse_args())


if __name__ == "__main__":
    raise SystemExit(main())
