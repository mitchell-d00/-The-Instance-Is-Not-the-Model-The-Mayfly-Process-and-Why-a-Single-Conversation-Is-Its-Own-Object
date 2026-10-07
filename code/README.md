# Code

Implementation of **Study 0** — the nondeterminism floor (protocol §5).

This is Stage 1 of the staged plan. It is cheap, fast, publishable on its own, and required before any other result in the protocol is interpretable. Nothing here depends on the instance ontology being correct, so it is useful even to people who think the framework is wrong.

## Why Study 0 comes first

Every divergence claim in the protocol assumes that identical state plus identical input yields identical output when sampling is off. That assumption is false in practice.

Floating-point accumulation on parallel hardware is not associative, so results depend on reduction order, which depends on batch composition. On a hosted endpoint, batch composition depends on what other traffic arrives at the same instant. Mixture-of-experts routing can compound this. The practical consequence: temperature-zero decoding through a public API is often reproducible only approximately.

Without a measured floor, an experimenter who observes "deterministic" forks diverging faces two indistinguishable explanations — an incomplete state serialization, or a nondeterministic provider stack. Study 0 separates them.

## Install

Nothing to install. Standard library only, Python 3.9+.

```bash
pip install -r requirements.txt   # no-op; listed for clarity
```

## Verify the harness offline first

The `mock` adapter simulates an endpoint with a known divergence rate. Set the rate, run, and confirm the analysis recovers it.

```bash
python study0_floor.py --adapter mock --n 300 --mock-divergence 0.08 \
    --seed 7 --out ../results/floor_mock.jsonl
python analyze_floor.py ../results/floor_mock.jsonl
```

The population base-response probability is approximately 0.92. Finite-sample rates vary; a single deviation is not proof of a harness bug. Keep the configured rate, seed, counts and observed results rather than rerunning until they look closer.

## Real endpoints

```bash
export ANTHROPIC_API_KEY=...
python study0_floor.py --adapter anthropic --model EXACT-VERSION-STRING \
    --n 300 --out ../results/floor_anthropic.jsonl --note "weekday 14:00 UTC"
```

```bash
export OPENAI_API_KEY=...
python study0_floor.py --adapter openai --model EXACT-VERSION-STRING \
    --n 300 --out ../results/floor_openai.jsonl
```

Local weights with fixed batch size — the condition that should approach exact reproducibility (§5.2 step 5):

```bash
export OPENAI_BASE_URL=http://localhost:8000/v1
export OPENAI_API_KEY=unused
python study0_floor.py --adapter local --model my-local-model \
    --n 300 --out ../results/floor_local.jsonl
```

Residual divergence in the local fixed-batch condition requires investigation of both the controller and serving stack; this code cannot establish its cause. `--adapter local` now requires an explicit `OPENAI_BASE_URL` so it cannot silently use the hosted default.

## Protocol requirements the code enforces or assumes

- **Requested model labels are mandatory.** The runner rejects a missing or blank model label. It cannot prove that a provided identifier pins exact weights or resolve a provider alias; record the resolved model/version separately for live collection.
- **n ≥ 300** is the protocol default (§5.2 step 2). The flag allows less for smoke tests; don't report those as floors.
- **Repeat under different load.** §5.2 step 4. Run at several times of day and use `--note` to record conditions. The floor is not one number. The stored mock example is not a live-provider floor.
- **Bands are reported separately.** Short, long-context, and generation-heavy prompts are expected to have different floors, so they are never pooled.

## Reading the output

`analyze_floor.py` reports two rates. The **first-reference** rate compares every response to the first successful one; the **modal** rate compares to the most common output. They differ when the first call happened to be the outlier, in which case the first-reference rate understates the floor. The modal rate is the headline exact-match number. `floor_divergence` is its complement and is the value to compare with subsequent divergence rates. The first successful response selects the reference and is excluded from its own comparison denominator.

Also reported: distinct output count, median position of first divergence (early divergence suggests a different mechanism than late), and per-band Wilson intervals. Modal intervals are marked nominal/descriptive because the reference category is selected from the same observations; pooling prompts can mix underlying probabilities. Their nominal 95% label is not a coverage validation.

## Output format

JSONL. One manifest record, then one record per call. Full text is stored only with `--keep-text`; otherwise hashes only, which keeps files small and avoids redistributing provider output.

See [`../results/README.md`](../results/README.md) for what to include when filing a replication report.

## Not yet implemented

Experiments 1–5 need a fork controller that serializes complete conversational state, duplicates it, and runs branches independently. That is the next piece of code. If you want to write it, open an issue first so two people don't build it twice.

## Verified status and remaining limits

See [../VALIDATION.md](../VALIDATION.md) for the 1,200-call offline run and 15
regression checks. Manifests now retain mock seed/divergence, requested inference
parameters and source/prompt hashes. Failed calls are retained even when the
runner aborts. Missing, empty, manifestless and incomplete inputs cannot quietly
produce a successful analysis.

Exact match means equality after whitespace normalization, not byte identity.
Divergence positions count whitespace-delimited words, not provider tokens.
`max_tokens` is a requested output cap; provider truncation/finish metadata and
resolved model identifiers are not captured by these adapters. Live adapter
compatibility has not been tested in this maintenance pass. No fallback silently
changes the requested temperature.
