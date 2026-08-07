# Results

Empty by design. Run outputs go here.

`.jsonl` and `.csv` files are gitignored so that large raw runs don't bloat the repository. To contribute a result, either commit a summary and link the raw data externally, or open an issue and it can be whitelisted.

## What a contributed result must include

A result without these is not reproducible and can't be used:

| Field | Why |
|---|---|
| Exact model version string | "GPT-4" or "Claude" is not a version. Provider-issued identifiers only. |
| Inference parameters | Temperature, top-p, max tokens, seed if exposed. |
| Study 0 floor | Any divergence claim must state the floor it is measured against, for the matching provider and length band. |
| Timestamps and load conditions | Batch composition varies with traffic; the floor is not one number. |
| Deviations from the protocol | Sample sizes, skipped controls, substituted measures. Deviating is fine. Hiding it isn't. |
| Analysis code | Or at minimum the exact commands run. |

## Format

Study 0 writes JSONL: one manifest record, then one record per call.

```json
{"record":"manifest","adapter":"anthropic","model_label":"...","n_per_prompt":300,
 "max_tokens":256,"started_utc":"...","note":"weekday 14:00 UTC","protocol":"Study 0, v2.0"}
{"record":"call","prompt_id":"short_factual","band":"short","rep":0,"utc":"...",
 "latency_s":0.83,"sha256":"...","chars":142,"exact_match_to_ref":true,
 "first_divergent_token":-1,"text":null,"error":null}
```

Full output text is stored only under `--keep-text`. Hashes are enough for the floor calculation and avoid redistributing provider output at scale.

## Filing a result

Open a [replication report](../../../issues/new?template=replication.yml).

**Null results are wanted.** The protocol commits to publishing failures with the same prominence as successes, and a repository that only accumulates confirmations is not doing science. If the predictions fail, that is a finding.
