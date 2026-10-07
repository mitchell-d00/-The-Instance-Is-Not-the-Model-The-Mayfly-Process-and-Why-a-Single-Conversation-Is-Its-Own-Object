# Changelog

Substantive revisions are listed here. Where a change was prompted by a
critique, the issue is named. Generated `.pdf` and `.txt` artifacts are
rebuilt from `.md` sources on every document change and are not listed
separately.

## Repository maintenance — October 2026

- Recorded a synthetic Study 0 validation: 1,200 calls, mock divergence 0.08,
  seed 7; no live provider or Experiments 1–5 results.
- Added 15 regression tests, explicit divergence-floor fields, first-reference
  self-comparison exclusion, null intervals for absent observations and a true
  median for divergence positions.
- Added manifest settings and hashes; retained the final failed call on abort;
  missing/invalid/incomplete analysis inputs return nonzero status.
- Validated basic runner parameters and prohibited a silent hosted fallback
  when `--adapter local` lacks `OPENAI_BASE_URL`.
- Labeled modal Wilson intervals nominal/descriptive; no calibration guarantee.
- Removed identical duplicates and empty note placeholders, normalized the
  protocol directory casing, and restored ignore rules and issue templates
  from the archive before deleting that redundant archive.
- Paper and protocol bodies and generated artifacts are unchanged.

## Paper — *The Instance Is Not the Model*

### v1.1 — August 2026
- Retitled from *The Mayfly Process*; the mayfly is now a subtitle, since
  §2 limits how far the metaphor extends and leading with it promised a
  biological argument the paper does not make.
- **New §3, The Redundancy Objection.** States the objection at full
  strength and answers it: causal availability is time-indexed and
  trajectory-relative; the system is conditioned predominantly on its own
  prior output; KV caching supplies actual resource ownership in deployed
  serving systems. Concedes that inference events are discontinuous and
  argues that process continuity never required uninterrupted execution.
- **§5.** Individuation criterion restated as a chain of overlapping links
  rather than a shared element. Continuity does not require that any
  content persist end-to-end.
- **§9.** Truncation reframed against that criterion: what truncation
  removes is content, not continuity. The trajectory persists and gets
  poorer. Residue retained — no principled line is claimed between a
  heavily impoverished instance and a fresh one.
- **§8.** Imported value framed up front as an instance-level property,
  to block a moral-status reading the section does not support.
- **New §13, What the Instance Ontology Predicts.** Three falsifiable
  predictions: commitment entrenchment, fork divergence, truncation
  signature.
- **§14.** Added a predictive-failure kill condition.

### v1.0 — August 2026
- Initial preprint.

## Protocol — *Testing the Instance Ontology*

### v2.0 — August 2026
- **Hypotheses reordered by evidential weight.** Predictive redundancy
  (H6) is now primary; H1 is labeled a manipulation check and is not
  treated as a finding.
- **New Study 0, the nondeterminism floor.** Nominally deterministic
  decoding is not reliably reproducible through hosted endpoints;
  without a measured floor, no divergence claim is interpretable. H0-D
  reformulated to predict equality at the floor rather than exact
  equality.
- **Experiment 5 fully specified.** Nested representations R1–R4, grouped
  cross-validation by seed trajectory to prevent prefix leakage, and a
  preregistered predictive margin published before collection.
- **Experiment 4 expanded.** H5b — truncated versus fresh reconstruction
  — promoted to its own hypothesis with blinded classification. Stated
  numerical confidence demoted; loss detection is now primary, with
  hedging rate, clarification-seeking, and log-probabilities as
  convergent measures.
- **Experiment 3.** Dilution confound named; total-length structure
  control added as a preregistered condition rather than a robustness
  check.
- **Experiment 1** reduced to a manipulation check.
- **Persistence extension removed.** Deleting one of three identical
  copies and verifying the others restore is a demonstration of what
  "copy" means, not a measurement.
- **Staged execution plan added** (§4.1), so each stage is independently
  publishable and Stage 1 costs almost nothing.

### v1.0 — August 2026
- Initial protocol.
