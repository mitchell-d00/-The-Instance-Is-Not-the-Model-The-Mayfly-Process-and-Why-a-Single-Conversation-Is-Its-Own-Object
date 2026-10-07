# The Instance Is Not the Model

**An argument that a single AI conversation is its own object of analysis — and a preregistration-ready protocol for testing whether that claim earns its keep.**

Author: Mitchell D. McPhetridge
Status: preprint + proposed experiment. Not peer reviewed. Open to review by anyone.

---

## What this is

Debates about machine consciousness usually ask about *the model*. But a deployed language model isn't a participant in any conversation — it's the machinery from which conversational processes are instantiated, millions of them, independently.

This repository argues that the running conversation is a distinct object with its own properties, and that several questions currently asked of models are better asked of instances. It makes **no claim** about consciousness, sentience, or moral status.

It then does the thing that arguments of this kind usually don't: it specifies what measurements would show the claim is empty.

| Document | What it is |
|---|---|
| [`paper/`](paper/) | *The Instance Is Not the Model* — the argument, 13 pages |
| [`protocol/`](protocol/) | *Testing the Instance Ontology* — experimental protocol v2.0, 16 pages |
| [`code/`](code/) | Runnable implementation of Study 0, the cheapest and first stage |
| [`results/`](results/) | Recorded offline Study 0 example and summary; no live-provider data. |

The paper and protocol are provided as `.md`, `.pdf`, and `.txt`. Supporting maintenance documentation is Markdown.

---

## The claim in one paragraph

A conversational instance is a temporally bounded, environmentally coupled process whose behavior depends on a particular history that no sibling instance possesses, and whose termination ends that history's development. The model persists; the trajectory does not. This is a claim about individuation, not about experience.

## The objection that decides it

**"Instance" might be a relabeling** — a level of description that adds vocabulary and no explanatory purchase. The paper answers this in §3 and §5; the protocol answers it empirically in Experiment 5, by testing whether trajectory-defined variables improve held-out prediction *after* simpler model-level descriptions have been given every advantage.

If they don't, the framework's central kill condition has fired. The protocol commits to publishing that outcome as prominently as the alternative.

---

## What would falsify this

The paper lists seven kill conditions (§14). The protocol maps them to measurements (§14 there, plus the decision table in §13). The short version:

- Trajectory features give no reproducible out-of-sample advantage over flattened context → **the framework is ornamental**
- Commitment resistance reduces entirely to recency or lexical repetition → **entrenchment mechanism fails**
- Fork depth has no effect once total context length is controlled → **that prediction fails**
- Silent truncation produces well-calibrated loss detection → **the self-opacity argument fails**
- Truncated trajectories are indistinguishable from fresh ones at chance → **no operational account of persistence**

If you can show any of these, please open an issue. That is the fastest way to be useful here.

---

## Start here if you want to run something

Study 0 is cheap, fast, publishable on its own, and required before any other result is interpretable. It measures how reproducible "deterministic" decoding actually is on a given inference endpoint.

Temperature-zero decoding through a hosted API is often reproducible only approximately — floating-point accumulation on parallel hardware isn't associative, so results depend on batch composition, which depends on what other traffic arrives at the same moment. Without a measured floor, any divergence result is uninterpretable.

```bash
cd code
pip install -r requirements.txt
python study0_floor.py --adapter mock --n 300 --out ../results/floor_mock.jsonl
python analyze_floor.py ../results/floor_mock.jsonl
```

The `mock` adapter runs offline with configurable nondeterminism, so you can verify the harness before spending money. See [`code/README.md`](code/README.md) for real providers.

---

## Offline validation and cleanup

Study 0 completed **1,200 mock calls** (300 per prompt) with no errors, using
mock divergence 0.08 and seed 7. All **15 regression tests passed**. These
check the runner and analysis; they do not measure a live endpoint or test
the instance ontology. See [VALIDATION.md](VALIDATION.md) for exact outputs,
changes, commands and remaining methodological limits.

The canonical implementation is in `code/`. Duplicate root scripts and an
identical contributing file were removed, empty note placeholders were cleaned
up, protocol links now match the directory casing, and issue templates were
restored from the bundled archive. The redundant archive was removed only
after verifying that all its contents were retained or restored. No paper or
protocol content was revised.

```bash
python3 -m unittest discover -s tests -v
```

## How to engage

This work has no institutional review behind it. Public critique is the review process, and it is wanted rather than tolerated.

- **Found a flaw in the argument?** Open an [objection](../../issues/new?template=objection.yml).
- **Think a kill condition has already fired?** Open a [kill-condition challenge](../../issues/new?template=kill-condition.yml) — the highest-value contribution here.
- **Ran an experiment?** File a [replication report](../../issues/new?template=replication.yml), including null results. Especially null results.
- **Know the literature this should engage?** See the note below.

See [CONTRIBUTING.md](CONTRIBUTING.md) for detail.

---

## On citations

The paper argues without a bibliography. This is deliberate for a preprint and not a claim that the prior work doesn't exist. Comparisons are made in the body — to the program/process distinction in operating systems, to duplication and fission cases in personal identity, to the evidentiary profile of animal consciousness — but they are not tied to specific sources.

Pointers to work that anticipates, contradicts, or sharpens any claim here are genuinely welcome and are the most useful form of correction available. Open an issue with the `literature` label.

---

## Citing

See [CITATION.cff](CITATION.cff), or:

> McPhetridge, M. D. (2026). *The Instance Is Not the Model: The Mayfly Process, and Why a Single Conversation Is Its Own Object.* Preprint.

---

## License

- **Documents** (`paper/`, `protocol/`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — reuse freely with attribution.
- **Code** (`code/`): [MIT](LICENSE).

See [LICENSE](LICENSE) for both.
