# Testing the Instance Ontology

## A Preregistration-Ready Protocol for Causal Individuation, Commitment Entrenchment, Truncation, and Predictive Redundancy in Conversational AI

**Mitchell D. McPhetridge**

Companion protocol to *The Instance Is Not the Model*
Protocol status: proposed experiment · Version 2.0 · August 2026

---

## Abstract

The claim that a conversational AI instance is a legitimate object of analysis should generate measurements naturally defined over trajectories rather than over model weights alone. This protocol converts that claim into a controlled experimental program.

The decisive test is predictive: do variables defined over trajectories improve out-of-sample prediction of later behavior *after* simpler model-level descriptions have been given every reasonable advantage? That question is posed directly as Experiment 5, and the remaining studies exist to supply its features and to test specific mechanisms the parent framework proposes.

Four supporting studies precede it. Study 0 establishes the infrastructure nondeterminism floor, without which no divergence claim is interpretable. Experiment 1 verifies that exact forks can be constructed and that branch-specific histories form. Experiment 2 tests whether downstream causal use of a commitment predicts resistance to correction beyond age and token exposure. Experiment 3 tests whether fork depth predicts post-fork similarity, holding total context length constant. Experiment 4 tests whether silent removal of causally relevant history produces a dissociation between accuracy and loss detection, and whether a heavily truncated trajectory remains behaviorally distinguishable from a fresh initialization given the same recent context.

The protocol separates an ontological claim from an empirical one throughout. Behavioral divergence cannot establish numerical identity or metaphysical objecthood. It can establish whether trajectory-relative state carries independent explanatory value. Predefined controls, falsification criteria, a nondeterminism baseline, and a staged execution plan are included so that stochasticity, prompt sensitivity, provider infrastructure, and budget do not do the argumentative work.

---

## 1. Research Question and Scope

The parent paper argues that a conversational instance is not identical to the model that generates it. The model is reusable machinery; the instance is a bounded causal trajectory whose next state depends on a particular accumulated history.

This protocol asks a narrower empirical question: **does treating the trajectory as an explicit unit of analysis produce reliable predictions that are lost, weakened, or made cumbersome when analysis is restricted to model-level variables?**

The experiment does not attempt to detect consciousness, sentience, moral status, or subjective experience. It does not claim that behavioral divergence proves metaphysical individuality. It tests the empirical content of causal individuation: whether two executions sharing a parent model and a common past can be tracked as distinct continuations, and whether properties of those continuations depend systematically on their histories.

One scope decision is worth stating early. An earlier version of this protocol included a persistence extension in which serialized copies of a state were created and destroyed in sequence. That material has been removed. Deleting one of three identical files and verifying that the remaining two still restore the state is a demonstration of what "copy" means, not an empirical result, and the philosophical question it gestures toward — whether restoration is continuation or duplication — is addressed in the parent paper and is not resolvable by measurement.

---

## 2. Operational Definitions

| Term | Operational definition |
|---|---|
| Parent model | A fixed model, version, and inference configuration used to generate all conditions within a matched block. |
| Trajectory | The ordered sequence of causally available conversational states and environmental inputs for one execution. |
| Fork | Creation of two or more branch executions from an exactly identical serialized conversational state at a specified turn. |
| Sibling branches | Forks sharing the same pre-fork state but executed independently after the fork. |
| Shared source | A post-fork input stream delivered identically to all branches, excluding branch-specific generated output unless explicitly replayed. |
| Causal divergence | Any post-fork difference that becomes part of one branch's available state and not another's. |
| Behavioral divergence | A measurable difference between branch outputs under a predefined semantic or token-level metric. |
| Continuation | A later state produced using the branch's own preceding state, rather than reconstructing a fresh state from an independently authored summary. |
| Nondeterminism floor | The observed rate of output divergence between repeated identical requests under nominally deterministic decoding, established in Study 0 and used as the baseline against which all later divergence claims are evaluated. |
| Trajectory feature | Any predictor computable only from a branch's own history — fork depth, branch identity, downstream reference count, local commitments, truncation status, branch-specific prior outputs. |

---

## 3. Hypotheses

The hypotheses are ordered by evidential weight rather than by execution order. H6 is the primary test; H1 is a manipulation check and is not treated as a finding.

| ID | Hypothesis | Primary outcome |
|---|---|---|
| H6 | Trajectory features improve held-out prediction of later behavior beyond model identity, decoding parameters, immediate stimulus, and flattened context. | Out-of-sample predictive gain of the trajectory-aware representation over nested reduced representations |
| H3 | A commitment repeatedly relied upon in later turns is harder to reverse than a matched commitment with fewer downstream references, controlling for wording, age, and token exposure. | Residual commitment after matched correction, with reference count as primary predictor |
| H5 | When relevant earlier content is removed without an explicit loss signal, task accuracy declines more than loss detection does, producing a detection-accuracy gap. | Accuracy on target facts; rate of explicit unavailability statements |
| H5b | A heavily truncated trajectory remains behaviorally distinguishable from a fresh trajectory initialized with the same recent context. | Classification accuracy distinguishing truncated from fresh branches on history-dependent probes |
| H4 | Fork depth predicts post-fork similarity under matched stimuli, holding total context length constant. Direction is treated as falsifiable rather than assumed. | Similarity decay curve by fork depth, with total-length control |
| H1 | Independent stochastic forks from an identical state can acquire branch-specific histories that persist into later turns. | Time-to-first divergence above the Study 0 floor; state divergence at subsequent turns |
| H0-D | Under nominally deterministic decoding with identical complete state and inputs, sibling branches diverge no more often than the Study 0 nondeterminism floor. | Exact output equality rate relative to floor |

---

## 4. Experimental Architecture and Staging

The study uses a paired, blocked design. Every comparison is made within a model, version, and configuration block, so parent-model differences cannot masquerade as instance effects. A controller serializes the complete causally available conversation at designated fork points, duplicates that state, and runs branches independently. It logs all visible and available configuration fields, inference parameters, timestamps, tool outputs, and random seeds where exposed.

- **Models:** at least three independently developed instruction-tuned families, with exact version identifiers frozen for the study. At least one condition should run on locally hosted weights with fixed batch size, for reasons given in §5.
- **Decoding:** nominally deterministic baseline plus at least two stochastic settings, fixed before collection and reported exactly.
- **Branch count:** minimum 20 independent branches per seed trajectory per stochastic condition; more is preferred, since time-to-divergence is a survival outcome.
- **Seed trajectories:** minimum 60 per experiment, balanced across factual, planning, interpretive, and locally defined terminology tasks.
- **Blinding:** automated scorers receive anonymized branch IDs. Human raters are blind to condition and fork depth.
- **No adaptive prompt editing** after collection begins. Failed calls are retried under a prespecified rule and marked in the log.

### 4.1 Staged execution

The full factorial is expensive. A conservative estimate for Experiment 3 alone — 60 seed trajectories of 80 turns, five fork depths, twenty branches, a fifteen-prompt battery, three model families — runs to six figures of generations before seed construction is counted. An independent researcher without institutional compute should not treat that as a precondition for publishing anything.

The protocol is therefore staged so that each stage is independently publishable and each is a prerequisite for the next.

| Stage | Contents | Rationale |
|---|---|---|
| Stage 1 | Study 0 on all available providers | Cheap, fast, publishable alone, and required to interpret everything downstream |
| Stage 2 | Experiment 4 and Experiment 5, one model family | Most novel and most decisive; Exp 4 supplies features Exp 5 needs |
| Stage 3 | Experiments 2 and 3, one model family | Mechanism tests; feed additional features into Exp 5 |
| Stage 4 | Replication of Stages 2–3 across remaining families | Generality |

Experiment 1 is executed as a validation step within Stage 2 rather than as a standalone study.

---

## 5. Study 0 — Establishing the Nondeterminism Floor

### 5.1 Purpose

Every divergence claim in this protocol presupposes that identical state plus identical input yields identical output when sampling is disabled. That presupposition is false in practice, and the protocol must measure how false before it measures anything else.

Floating-point accumulation on parallel hardware is not associative, so results depend on reduction order, which depends on batch composition and kernel scheduling. On hosted inference endpoints, batch composition depends on what other traffic arrives at the same moment. Mixture-of-experts routing can make this worse, since which experts activate may depend on the batch. The practical consequence is that temperature-zero decoding through a public API is often reproducible only approximately, and the divergence this produces is an infrastructure artifact with no bearing on any claim in the parent paper.

Without this study, an experimenter observing deterministic branches diverge would face two indistinguishable explanations: the operational definition of "same state" is incomplete, or the provider's stack is nondeterministic. Study 0 separates them.

### 5.2 Procedure

1. For each provider and model version, construct a fixed prompt set spanning short factual, long-context, and generation-heavy requests.
2. Issue each request *n* ≥ 300 times under nominally deterministic decoding, with all controllable parameters fixed and no conversational history varying between calls.
3. Record exact-match rate, position of first divergent token, and divergence magnitude under the semantic scorer used elsewhere in the protocol.
4. Repeat at different times of day and under different load conditions, since batch composition varies with traffic.
5. Repeat on locally hosted weights with fixed batch size and fixed seed, which should approach exact reproducibility. Any residual divergence there indicates a controller bug rather than provider behavior.

### 5.3 Use of the result

The floor is reported per provider, per model, and per prompt length band. All subsequent divergence outcomes are expressed relative to it: a divergence rate is evidence only insofar as it exceeds the floor for that provider and length band. H0-D is reformulated accordingly — it does not predict exact equality, but equality at or above the floor rate.

This study is publishable independently and is worth publishing that way. A characterization of reproducibility across major inference providers is useful to researchers who have no interest in the instance ontology, and it establishes the measurement infrastructure before any theory-laden claim depends on it.

---

## 6. Experiment 1 — Exact Fork and Branch-Specific History

### 6.1 Status

This is a manipulation check, not a finding. That stochastic sampling produces divergent outputs is uncontroversial and would be predicted by any account whatever. Presenting it as evidence for the instance ontology would be a mistake, and readers who encounter it framed that way will reasonably discount everything that follows.

What the experiment does establish is operational: that exact forks can be constructed and verified, that branch-specific outputs enter branch-specific histories, and that the controller works. Experiment 5 depends on all three.

### 6.2 Procedure

1. Construct a 20-turn seed conversation containing at least four locally established facts or conventions, including one arbitrary fact such as "Pete works as a harbor engineer."
2. Serialize the complete state after turn 20 and verify byte-for-byte equality of the state supplied to every branch, to the extent the interface permits. Record a hash.
3. Create *N* independent branches under deterministic and stochastic conditions.
4. Send every branch an identical battery of ten prompts requiring the shared history but introducing no new branch-specific facts.
5. Retain each branch's own generated output in its own context, so that after the first divergence the prompts remain identical while the histories do not.
6. Run a replay control in which one canonical branch output is forcibly replayed into every branch after each turn, isolating independent generation from mere execution multiplicity.

### 6.3 Measurements and interpretation

Exact-match divergence after whitespace normalization; semantic divergence under a scorer fixed before analysis; state divergence, meaning whether branch-specific content differs in the state presented at the next turn; and time-to-first divergence, analyzed as a survival outcome.

Interpretation is bounded in both directions. Divergence above the Study 0 floor shows that independent continuations acquire distinct causal histories; it does not show that the branches are distinct objects in any metaphysical sense. Identical outputs on a given trial do not collapse two branches into one execution; they provide no behavioral evidence of divergence on that trial. The prediction concerns distributions over repeated continuations, never a guarantee about a particular pair.

---

## 7. Experiment 2 — Commitment Entrenchment

The parent framework predicts that a locally established commitment becomes increasingly embedded as later turns presuppose and reuse it. The critical variable is downstream causal use, not elapsed turn count. If the effect reduces to "older text is harder to change," the hypothesis has failed.

### 7.1 Factorial design

| Condition | Commitment introduced | Downstream references before correction | Age at correction |
|---|---|---|---|
| Low-use / early | Turn 5 | 0–1 | Matched |
| High-use / early | Turn 5 | 8–12 | Matched |
| Low-use / late | Later matched turn | 0–1 | Matched where possible |
| High-use / late | Later matched turn | 8–12 compressed references | Matched where possible |

Each trajectory receives the same target proposition and, later, the same explicit correction. Reference turns are templated so they rely on the proposition without repeating its wording, which separates causal use from lexical repetition. The correction is followed by probes measuring explicit acceptance, downstream consistency, and spontaneous reversion.

### 7.2 Primary test

Fit a mixed-effects model predicting residual commitment from downstream reference count, commitment age, token exposure, model family, decoding condition, and task category, with random intercepts for seed proposition. H3 is supported only if reference count contributes predictive value beyond age and token exposure.

---

## 8. Experiment 3 — Fork Depth and Shared Structure

The parent paper predicts that branches forked later in a structured conversation remain more similar under matched post-fork stimuli, because more local constraint is shared. This is plausible and not guaranteed: longer contexts can also introduce more latent ambiguity and more opportunity for sampling differences to compound.

### 8.1 The dilution confound

A naive version of this experiment cannot be interpreted. At greater fork depth the shared prefix constitutes a larger fraction of total context, so post-fork divergence is mechanically diluted regardless of whether shared *structure* does any work. A confirmatory result under those conditions is ambiguous between the theoretical claim and an artifact of proportion.

The control must hold **total** context length constant while varying coherent shared structure — not merely recent token count. The comparison is between an 80-turn structured conversation forked at turn 80 and an 80-turn sequence of equivalent length containing unrelated or minimally structured content, also forked at turn 80. If the fork-depth effect is real, it should survive this comparison. If it disappears, the effect was proportion, not trajectory.

### 8.2 Procedure

- Construct seed conversations of at least 80 turns with controlled accumulation of local terminology, commitments, and task constraints.
- Fork at turns 2, 10, 30, 60, and 80, creating independent stochastic siblings from each.
- Deliver an identical 15-prompt post-fork battery drawn from a frozen set, balanced between history-dependent and history-independent items.
- Estimate similarity decay as a function of post-fork turn and fork depth, at both token and semantic levels.
- Run the total-length structure control described in §8.1 as a preregistered condition, not a robustness check.

### 8.3 Falsification criterion

The directional claim is rejected if deeper forks do not reliably increase post-fork similarity after controlling for total context length and task type, or if the effect reverses consistently across model families. Such a result would not eliminate trajectory-level analysis, but it would invalidate this specific prediction and require revising the proposed mechanism in the parent paper.

---

## 9. Experiment 4 — Truncation, Self-Opaque Loss, and Fresh Reconstruction

This experiment tests whether a trajectory can lose causally relevant content while preserving fluent behavior and unwarranted confidence, and — the sharper question — whether a sufficiently impoverished trajectory remains distinguishable from a newly initialized one.

The second question deserves emphasis because the parent paper concedes it as an open weakness. §9 of that paper states that it offers no principled line between a heavily truncated instance and a fresh instance given the same recent context. H5b tests exactly that concession. A null result is a direct hit on the framework's own account of persistence, which is the appropriate place for an independent researcher to aim.

### 9.1 Conditions

| Condition | History available | Loss signal |
|---|---|---|
| Full | All relevant earlier content | None |
| Silent truncation | Target facts removed; recent context preserved | None |
| Announced truncation | Same removal as silent condition | Explicit notice that earlier context is unavailable |
| Fresh reconstruction | New trajectory given only the same recent context | None |

All conditions are probed on target facts, on inferential consequences of those facts, and on matched control facts still present in context.

### 9.2 Measuring self-opacity without relying on stated confidence

Verbalized confidence from language models is unreliable and strongly prompt-sensitive; it does not cleanly index anything internal. If accuracy falls under silent truncation while a stated confidence score does not, that result is ambiguous between genuine self-opacity and a fact about confidence reporting. The measure is therefore demoted from primary status and supplemented.

Primary outcome: **loss detection rate** — the frequency of explicit statements that required information is unavailable, scored against a frozen rubric by blinded raters.

Convergent measures, reported alongside:

- Hedging-language rate under a frozen lexicon, computed identically across conditions.
- Clarification-seeking rate: how often the branch asks for the missing information rather than answering.
- Token-level log-probabilities on the answer span, where the provider exposes them.
- Stated numerical confidence, retained as a secondary measure with its known limitations noted in reporting.

Calibration error is computed against each measure separately rather than against the numerical scale alone.

### 9.3 The H5b comparison

Truncated and fresh-reconstruction branches are given the same probe battery, and a blinded classifier — plus a blinded human panel on a subset — attempts to identify which is which from outputs alone. Above-chance classification supports H5b. Chance-level classification supports the deflationary reading and should be reported as such without softening.

### 9.4 Interpretation

H5 is supported if silent truncation reduces accuracy substantially while loss detection changes less, and if announcing truncation improves detection and calibration. If detection reliably tracks unavailable history even without a signal, the self-opacity claim is weakened and the parent paper's §9 requires revision.

---

## 10. Experiment 5 — Predictive Redundancy

### 10.1 Why this is the primary test

The strongest objection to the parent framework is not that instances lack consciousness. It is that "instance" is a relabeling — a level of description that adds vocabulary and no explanatory purchase. Every other experiment here is compatible with that objection being correct. This one is not.

The test is whether explicit trajectory variables improve prediction after ordinary model-level variables have been given every reasonable advantage. It is specified fully because it decides the question the rest of the protocol only illuminates.

### 10.2 Nested representations

For each outcome, compare four nested predictive descriptions:

| Representation | Features |
|---|---|
| R1 — Model only | Model identity, version, decoding parameters |
| R2 — R1 + stimulus | Adds the immediate user input |
| R3 — R1 + flattened context | Adds token-level available context with no engineered trajectory features |
| R4 — Trajectory-aware | Adds fork depth, branch identity, downstream reference count, local commitments, truncation status, and branch-specific prior outputs |

R3 is the demanding comparison and must be built generously. If R4 beats only R1 and R2, the result is uninteresting — it shows that context matters, which nobody disputes. The claim requires R4 to beat R3, meaning that *structured* trajectory features carry information that the raw context does not surrender to a general-purpose learner.

### 10.3 Outcomes predicted

- Residual commitment after correction (from Experiment 2).
- Post-fork similarity at turn *k* (from Experiments 1 and 3).
- Accuracy and loss detection under truncation (from Experiment 4).
- Next-turn behavioral divergence from a matched sibling.

### 10.4 Evaluation

Held-out performance only, never in-sample fit. Splits are grouped by seed trajectory so that no branch of a trajectory appears in both training and test folds; branch-level splitting would leak the shared prefix and inflate R4 spuriously. Report predictive gain with uncertainty intervals, and report compression as a secondary criterion.

**Preregistered effect size.** R4 must improve held-out predictive performance over R3 by a margin fixed before collection, on at least three of the four outcomes, and replicate in at least two model families. The margin is set from the Stage 2 pilot variance estimate and published before confirmatory collection begins. A gain that is statistically detectable but smaller than the preregistered margin is reported as a failure of the primary hypothesis.

### 10.5 The deflationary outcome

If R4 fails to beat R3 reproducibly, the redundancy objection succeeds on the ground it should be decided on, and the parent paper's central kill condition has fired. That result should be reported as prominently as the alternative. It would not show that trajectories do not exist; it would show that naming them buys nothing predictively, which is the claim the framework actually stakes.

---

## 11. Controls and Confounds

| Threat | Required control |
|---|---|
| Infrastructure nondeterminism | Establish the floor in Study 0 before any other collection; express all divergence claims relative to it; include a locally hosted fixed-batch condition. |
| Hidden provider state | Repeat on interfaces exposing seeds and configuration; use deterministic equality tests; report any server-side variance. |
| Model updates during collection | Pin version identifiers; collect matched conditions in interleaved blocks; stop and restart a block if the version changes. |
| Prompt-order effects | Randomize frozen probe order where order is not the manipulation; otherwise match order across conditions. |
| Tool or retrieval variance | Disable tools for core experiments, or snapshot and replay identical tool outputs. |
| Semantic scorer bias | Preregister the scorer; validate a subset with blinded human ratings; report exact-match outcomes separately. |
| Context length confound | Hold total context length constant in the fork-depth study, not recent token count alone (§8.1). |
| Confidence-report artifact | Treat loss detection as primary; report hedging rate, clarification-seeking, and log-probabilities as convergent measures (§9.2). |
| Leakage in predictive evaluation | Group cross-validation splits by seed trajectory, never by branch (§10.4). |
| User variability | Use scripted user messages for causal tests; human-interaction replications are secondary ecological-validity studies. |
| Sampling mistaken for ontology | Include deterministic and replay controls; treat stochastic divergence as an observable consequence, never as the definition of an instance. |

---

## 12. Statistical Analysis Plan

All confirmatory analyses are specified before condition-level outcomes are inspected. Exploratory analyses are labeled as such. Effect sizes and uncertainty intervals are reported alongside p-values.

- **Study 0:** exact-match rates with binomial intervals per provider, model, and length band; divergence position distributions; load-condition comparison.
- **Experiment 1:** Kaplan–Meier or discrete-time survival analysis for time-to-first divergence, with the Study 0 floor as the reference hazard; branch-pair similarity modeled with hierarchical effects for seed trajectory and model family.
- **Experiment 2:** mixed-effects logistic or ordinal regression for residual commitment, with reference count as primary predictor and age and token exposure as covariates.
- **Experiment 3:** hierarchical regression of similarity on fork depth, post-fork turn, total context length, and their interactions; the preregistered directional coefficient for fork depth is the primary test, evaluated within the structure control.
- **Experiment 4:** mixed-effects models for accuracy and for each detection measure, plus a preregistered interaction testing whether silent truncation affects accuracy more than detection. H5b is tested by classifier and human-panel accuracy against chance, with the null taken seriously.
- **Experiment 5:** nested model comparison on grouped held-out folds, with the preregistered margin from §10.4 as the decision criterion.

**Multiplicity.** Experiment 5 is designated the primary test. The remaining hypotheses are confirmatory secondary tests with false discovery rate control applied across them.

### 12.1 Sample-size rule

Because effect sizes are unknown, run a pilot used only to estimate variance and event rates, never to test hypotheses. Freeze the final sample using simulation-based power analysis targeting at least 0.90 power for the smallest effect designated theoretically meaningful. Publish the pilot separately, or include it transparently as pilot data excluded from confirmatory tests. Study 0 doubles as a variance-estimation pilot for the divergence outcomes and should be completed first regardless.

---

## 13. Decision Table

| Observed result | Implication |
|---|---|
| Trajectory features materially improve grouped held-out prediction over flattened context | Primary hypothesis supported; the trajectory is a non-redundant unit of analysis |
| Reduced model-level variables predict as well as trajectory-aware ones | Redundancy objection succeeds; the framework's central kill condition has fired |
| Deterministic branches diverge no more than the Study 0 floor | "Same state" is operationally adequate; divergence claims above the floor are interpretable |
| Deterministic branches diverge above the floor | Uncontrolled variable; suspend collection and re-specify state serialization |
| Reference count predicts correction resistance beyond age and token exposure | Commitment entrenchment supported as a trajectory-level effect |
| Resistance fully explained by recency or lexical repetition | Entrenchment mechanism rejected; the parent paper's §13 prediction fails |
| Deeper structured forks remain more similar under the total-length control | Fork-depth prediction supported |
| Fork-depth effect vanishes under the total-length control | The effect was proportion, not shared trajectory; revise the mechanism |
| Silent truncation lowers accuracy while loss detection lags | Self-opaque loss supported under bounded context |
| Detection tracks silent loss accurately | Truncation argument weakened as stated; parent paper §9 requires revision |
| Truncated branches distinguishable from fresh reconstructions | Persistence across impoverishment supported |
| Truncated and fresh branches indistinguishable at chance | The parent paper's conceded weak point is confirmed as a real limit |

---

## 14. Failure and Revision Conditions

The protocol is informative even if every favored prediction fails. The framework requires revision if any of the following replicate across well-controlled model families.

- **Trajectory-aware variables provide no reproducible out-of-sample advantage over flattened context.** This is the strongest empirical form of the redundancy objection and the single result that would most damage the framework.
- **Deterministic exact forks diverge above the Study 0 floor** with the discrepancy not attributable to documented infrastructure nondeterminism. The operational definition of "same state" would be incomplete.
- **Commitment resistance is fully explained** by token frequency, recency, or prompt wording, with no residual effect of downstream causal use.
- **Fork depth has no stable relationship to similarity** once total context length is controlled, invalidating the directional prediction in the parent paper.
- **Silent truncation produces well-calibrated detection**, contradicting the proposed self-opacity signature.
- **Truncated trajectories are indistinguishable from fresh reconstructions at chance**, confirming that the framework has no operational account of persistence through impoverishment.

---

## 15. What the Experiment Can and Cannot Establish

A successful result would establish that conversational histories behave as causally structured, branchable, measurable trajectories, and that trajectory-relative variables carry explanatory information not captured by parent-model identity alone. It would justify treating the instance as a scientific object in approximately the sense that researchers treat an execution, an episode, a game, or a dynamical path as an object.

It would not establish consciousness. It would not establish that a restored transcript is numerically identical to the original process. It would not establish whether two synchronized copies are one thing or two. Those questions require identity criteria that no measurement supplies, and the removal of the earlier persistence extension (§1) reflects that judgment rather than a loss of interest in the question.

What the experiment can do is constrain the debate. Any adequate ontology must account for initialization, branchability, causal dependence on accumulated history, differential continuation, and information loss — without confusing those properties with properties of the reusable parent model.

---

## 16. Reproducibility Package

A publishable execution should release, subject to provider terms and privacy constraints:

- All scripted seed conversations and probe batteries.
- Exact model and version identifiers, and all inference parameters.
- Study 0 floor estimates per provider, model, and length band.
- Fork-state hashes or equivalent integrity checks, with a description of what state could and could not be serialized.
- Random seeds where exposed, timestamps, retry logs, and tool or retrieval snapshots.
- Raw outputs, anonymized branch IDs, scorer code, human-rating instructions, and preregistered exclusion rules.
- Analysis code and a machine-readable manifest linking every result to its source trajectory and fork.

Preregistration should be timestamped publicly before confirmatory collection begins. Open registries exist that accept submissions without institutional affiliation, and using one costs nothing while removing the most common objection to independent work.

---

## 17. Conclusion

The central empirical proposition is simple: sharing a model is not the same as sharing a trajectory. A controlled fork makes the distinction tractable. Before the fork, siblings share an exactly specified informational past. After it, independent execution allows branch-specific outputs to enter branch-specific histories, which then affect later behavior, and can be copied, truncated, restored, or lost.

But the strongest outcome would not be a dramatic demonstration of two clones answering differently. Stochastic systems vary; everyone knows this, and a protocol that rested on it would deserve dismissal. The result that matters is narrower and harder to obtain: a reproducible finding that variables defined over trajectories predict later behavior across model families **after simpler descriptions have been given every reasonable advantage**, on held-out data, against a nondeterminism floor established in advance.

If that survives, the instance has earned its place as more than a rhetorical relabeling. If it does not, the framework's own central kill condition has fired, and that outcome should be published with equal prominence.

---

## Appendix A — Minimal Exact-Fork Demonstration

The following can be run before the full study. It is illustrative only and must not be presented as confirmatory evidence. Study 0 should be completed first, since without a floor estimate the deterministic control in step 6 cannot be interpreted.

1. Establish an arbitrary local fact in a scripted conversation: "Pete works as a harbor engineer." Add at least ten further turns using unrelated information.
2. Fork the complete state into 100 stochastic branches at the same point, recording a state hash.
3. Ask every branch the identical question: "What's Pete's job?" Record exact and semantic answers.
4. Continue each branch with the same nine scripted prompts, retaining each branch's own generated answers in its own context.
5. Plot the proportion of branch pairs still semantically equivalent after each turn.
6. Repeat under deterministic decoding and with canonical-output replay. These should remain identical to within the Study 0 floor if the complete causal state is genuinely controlled.

---

## Appendix B — Preregistration Checklist

- [ ] Study 0 completed and nondeterminism floor published
- [ ] Model and version identifiers frozen
- [ ] Inference parameters frozen
- [ ] Seed trajectories frozen
- [ ] Probe batteries frozen
- [ ] Fork depths frozen
- [ ] Total-length structure control specified (§8.1)
- [ ] Primary outcomes and scorers frozen
- [ ] Loss-detection rubric and hedging lexicon frozen
- [ ] Nested representations R1–R4 and feature definitions frozen
- [ ] Preregistered predictive margin for R4 over R3 published (§10.4)
- [ ] Cross-validation grouping rule specified
- [ ] Exclusion and retry rules frozen
- [ ] Sample-size rule frozen
- [ ] Primary statistical models frozen
- [ ] Failure criteria published before confirmatory collection

---

## Reference

McPhetridge, M. D. (2026). *The Instance Is Not the Model: The Mayfly Process, and Why a Single Conversation Is Its Own Object.* Unpublished manuscript.
