# Study 0 offline validation and maintenance

## Provenance and scope

Base commit: `25867a0fe0b6b44006eb767a78ec25bd0378bfbe`. Python 3.12; standard-library implementation.
The documented Study 0 mock path was run at 300 repetitions per prompt,
with four prompts across three bands: **1,200 calls, zero errors**.
The mock divergence parameter was fixed at 0.08 and seed at 7.
The generator settings were not changed to make the results look closer to
expectation. No live API requests, repeated-load study, local serving control,
Experiments 1–5, or ontology hypothesis tests were performed.

## Recorded outcomes

| Band | Successful calls | Modal exact match | Modal divergence |
|---|---:|---:|---:|
| Generation | 300 | 0.923333 | 0.076667 |
| Long context | 300 | 0.920000 | 0.080000 |
| Short, two prompts combined | 600 | 0.896667 | 0.103333 |

The underlying configured perturbation probability is 0.08. Finite samples
vary; a replacement token can also coincide with its original value. These
outcomes validate execution and bookkeeping, not a floor for any live endpoint.
The mock always emits twelve hash-derived words and ignores max_tokens, so
these bands do not simulate real differences in context/generation workloads.

The raw JSONL and both machine-readable and text summaries are in `results/`.
A separate zero-perturbation regression run verifies exact reproducibility.
Run timestamps and latency are collection records, not replicable data; seeded
mock response hashes, comparisons and counts are reproducible.

## Fixes made

- Removed three byte-identical root Python duplicates and the identical
  `CONTRIBUTING 2.md`; `code/` is the documented source of the implementation.
- Removed three whitespace-only `Note.md` placeholders. There were no blank
  README files. Meaningful README content was retained and updated.
- Renamed `Protocol/` to `protocol/`, matching existing documentation links.
- Restored `.github/` templates and `.gitignore` from the bundled archive.
  Every archived file was compared with the original tracked version or restored
  metadata before the archive was removed; no unique content was discarded.
- Recorded mock seed/divergence, requested parameters, source hashes, prompt
  hashes and normalization rules in the run manifest.
- Required an explicit endpoint for the local adapter instead of silently
  calling the hosted default. Missing model labels, invalid rates and invalid
  basic run sizes/delays are rejected.
- Retained failed-call records when the error limit aborts collection.
- Excluded the first successful response from comparison against itself.
- Reported divergence explicitly as `floor_divergence = 1 - floor_exact_match`.
  A divergence measurement must not be compared against an exact-match rate.
- Reported missing-data intervals as null, used the numerical median rather
  than an upper middle order statistic, and flagged incomplete runs.
- Missing files, empty files, missing manifests and malformed JSON do not
  return a successful analyzer exit status.

## Statistical boundaries

The Wilson formula is a binomial-proportion interval; see the
[NIST statistical handbook](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm).
Here the modal category is chosen using the same sample being summarized.
We therefore label modal intervals **nominal descriptive intervals** rather
than claiming calibrated post-selection coverage. Short-band pooling also
mixes two prompt-specific processes. A confirmatory analysis needs a declared
reference-selection and interval procedure appropriate to its sampling design.
We have not established that calibration in this pass.

Analysis is conditional on successful responses; errors are reported separately.
The protocol's infrastructure floor concerns divergences, not the complement
called exact match. Merely exceeding an observed floor numerically does not
supply a significance test or resolve differences in provider/load conditions.
No change has been made to the protocol's scientific hypotheses or analysis plan.

## Checks and reproduction

All **15 standard-library regression tests passed**. They cover seeded mock
replay and rate endpoints, invalid settings, reference selection, missing-data
handling, band separation, incomplete manifests, whitespace normalization,
Wilson boundaries, failing CLI inputs, manifest provenance and abort records.

```bash
python3 -m unittest discover -s tests -v
python3 code/study0_floor.py --adapter mock --n 300 \
  --mock-divergence 0.08 --seed 7 --out results/example_floor_mock.jsonl
python3 code/analyze_floor.py results/example_floor_mock.jsonl --json \
  > results/floor_mock_summary.json
python3 code/analyze_floor.py results/example_floor_mock.jsonl \
  > results/floor_mock_summary.txt
```

## Still open

- Experiments 1–5 and the fork controller are not implemented. No central
  ontology kill condition was tested or satisfied by these mock runs.
- Live API compatibility, repeat-load controls, exact resolved model versions,
  server fingerprints and provider finish/truncation metadata are unverified
  or not captured. A requested model identifier is not proof of pinned weights.
- The local control can diagnose problems but does not by itself identify
  whether a controller or serving stack caused residual divergence.
- Equality is after whitespace normalization, not byte-for-byte equality;
  divergence positions are word positions, not provider token indices.
- The code validates basic records, not arbitrary corrupted-data schemas or
  every possible scientific misuse. Legacy manifests lack per-prompt hashes
  and expected counts; their completeness is unknown rather than assumed.
- No changes were made to the paper/protocol text or their PDF/TXT versions;
  their assertions and preregistration decisions remain for scientific review.
