# Preregistration Checklist

Copy this into your registration record. Every box must be checked, with the
specifics filled in, **before confirmatory collection begins**. After
registration, changes are tracked as dated amendments rather than silent edits.

Registries that accept submissions without institutional affiliation exist and
cost nothing. Timestamping publicly beforehand removes the most common
objection to independent work.

## Before anything

- [ ] Study 0 completed; nondeterminism floor published per provider, model, and length band
- [ ] Stage being registered: ______________ (see protocol §4.1)

## Frozen before collection

- [ ] Model and version identifiers: ______________
- [ ] Inference parameters (temperature, top-p, max tokens, seed): ______________
- [ ] Seed trajectories (count, task balance, full text archived)
- [ ] Probe batteries (full text archived)
- [ ] Fork depths: ______________
- [ ] Total-length structure control specified (§8.1) — not recent-token-count alone
- [ ] Primary outcome per hypothesis
- [ ] Semantic scorer identified and version-pinned
- [ ] Loss-detection rubric and hedging lexicon (§9.2)
- [ ] Nested representations R1–R4 with exact feature definitions (§10.2)
- [ ] Preregistered predictive margin for R4 over R3, with its derivation (§10.4)
- [ ] Cross-validation grouping rule — grouped by seed trajectory, never by branch
- [ ] Exclusion rules and retry policy
- [ ] Sample-size rule and power analysis
- [ ] Primary statistical model per experiment
- [ ] Multiplicity plan (Experiment 5 primary; FDR across the rest)

## Published before confirmatory collection

- [ ] Failure and revision criteria (§14)
- [ ] Decision table (§13), including which outcomes count as fatal
- [ ] Commitment to publish null results with equal prominence

## Pilot

- [ ] Pilot used only for variance and event-rate estimation
- [ ] Pilot data excluded from confirmatory tests, or published separately
- [ ] Study 0 doubles as the variance pilot for divergence outcomes

## Amendments

Record each with a date, the reason, and whether it was made before or after
any confirmatory data was inspected. An amendment made after looking at
outcomes is not an amendment; it is an exploratory analysis, and should be
labeled that way.

| Date | Change | Reason | Data inspected? |
|---|---|---|---|
|  |  |  |  |
