# Contributing

This project has no institutional peer review. Public critique *is* the review process. Contributions that attack the work are more valuable than contributions that extend it.

## What is most useful, in order

**1. Firing a kill condition.**
The paper (§14) and protocol (§14) both list conditions under which the framework should be abandoned or revised. If you can show one has already been met — by argument, by existing literature, or by measurement — that is the single most valuable thing you can contribute. Use the *kill-condition challenge* issue template.

**2. Null results.**
If you run any part of the protocol and the predictions fail, please file it. A repository that only accumulates confirmations is not doing science. Null results are published here with the same prominence as positive ones. Use the *replication report* template.

**3. Literature pointers.**
The paper deliberately argues without a bibliography — see the note in the README. If you know work that anticipates a claim, contradicts it, or has already settled it, say so. Label the issue `literature`. "This was done in 1998" is a welcome message, not an unwelcome one.

**4. Objections to the argument.**
Anything from a load-bearing error to an equivocation you think is doing hidden work. Use the *objection* template.

**5. Methodological problems in the protocol.**
Confounds, underspecified measures, statistical errors, infeasible sample sizes. The protocol is not yet preregistered, so it is still cheap to fix.

## What is less useful

- Requests to soften the claims. They are already deliberately narrow.
- Arguments that the system is or isn't conscious. The paper takes no position on that and does not need one.
- Style feedback on the prose, unless the style is obscuring an argument.

## Ground rules

- **Attack the argument, not the author.** The author is a high-school dropout with no institutional affiliation. This is a fact about credentials, not about the argument, and it isn't a topic here in either direction.
- **Be specific.** "Section 8 conflates X and Y, and here's why it matters" beats "this is confused."
- **Cite when you can.** If a claim has been made before, a pointer is worth more than a paraphrase.
- **Disagreement is the point.** Nobody here is owed agreement, including the author.

## Pull requests

- **Documents:** edit the `.md` source only. The `.pdf` and `.txt` are generated artifacts and will be regenerated; don't hand-edit them.
- **Code:** keep dependencies minimal and pure-Python where possible. Anything that hits a paid API must also work under the `mock` adapter so contributors can test without spending money.
- **Data:** raw run outputs go in `results/` as JSONL, with the manifest fields described in `results/README.md`. Include the exact model version string. A result without a version string is not reproducible.

## Preregistration

The protocol is not yet registered. Once a stage is registered, its hypotheses and analysis plan are frozen and changes are tracked as amendments rather than silent edits. If you spot a problem, now is the time — after registration, fixing it costs credibility.

## Versioning

Documents are versioned in [CHANGELOG.md](CHANGELOG.md). Substantive revisions in response to a critique will name the issue that prompted them. If your objection changes the paper, you will be credited unless you ask not to be.
