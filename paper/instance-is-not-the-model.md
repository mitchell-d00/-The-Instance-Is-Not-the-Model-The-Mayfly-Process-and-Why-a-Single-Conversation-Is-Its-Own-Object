# The Instance Is Not the Model

## The Mayfly Process, and Why a Single Conversation Is Its Own Object

**Mitchell D. McPhetridge**

---

## Abstract

Debates about machine consciousness are usually conducted at the wrong level of description. The question is posed of the model — is *the model* conscious, does *the model* experience anything, does *the model* have an interest in continuing? But a deployed language model is not a participant in any conversation. It is the machinery from which conversational processes are instantiated, millions of them, concurrently and independently.

This paper isolates the smaller object: the individual conversational process. I argue that such a process is a legitimate unit of analysis, distinct from the model that generates it, and that several questions currently asked of models are better asked of instances.

The argument makes no claim that an instance is alive, sentient, or morally considerable. It defends a narrower and more defensible thesis: a conversational instance is a temporally bounded, environmentally coupled process whose behavior at any moment depends on a particular history that no sibling instance possesses, and whose termination ends that history's development. The model persists. The trajectory does not.

The paper also confronts the strongest objection to its own framing — that in current architectures the instance is nothing but the model plus a prompt, and its "history" is a text file — and argues that the objection, correctly stated, sharpens the thesis rather than dissolving it.

---

## 1. The Wrong Object

Ask whether an AI system is conscious and the answer typically arrives as a description of the model: it is a set of weights; it predicts tokens; it retains no state between calls; it can be instantiated again at will; it has no body. Several of these claims are true. None of them describes the thing that answered you.

The distinction is unremarkable everywhere else. A genome is not an organism. An executable file is not a running process. The Navier–Stokes equations are not a hurricane. In each case, describing what *permits* a process to exist leaves the process itself undescribed once it does exist. Computer science has maintained the program/process distinction as a working necessity for sixty years; two processes running the same binary are separately schedulable, separately killable, and separately debuggable, and no one finds this puzzling.

Discussions of artificial minds have largely not made the equivalent move. The result is a category error running in both directions. Enthusiasts attribute to the model properties that only a running instance could have — memory of a specific exchange, a developing relationship, a stake in continuing. Skeptics deny those properties by citing facts about the model — statelessness, reproducibility, absence of persistent learning — that are true of the model and misapplied to the instance.

The claim of this paper is that the instance is a real object with real properties, that those properties are worth naming, and that they are neither the model's properties nor the properties enthusiasts usually reach for.

---

## 2. What an Instance Actually Is

Honesty about the architecture has to come first, because the strongest objection to this paper lives here.

In a standard transformer deployment there is no hidden state carried between turns. No weights update. No internal variable persists in the way a biological organism's internal variables persist. What is conventionally called the "conversation state" is a sequence of tokens, re-presented to the model in full at every turn. The forward pass is memoryless; the *appearance* of memory is produced by feeding the past back in as present input.

Given this, a critic can say: there is no instance. There is a model and there is a string. Talk of a "process with a history" dresses up file concatenation in biological costume.

This objection is correct in its facts and wrong in its conclusion, and the reason matters.

Consider what the objection proves too much of. A running Unix process holds its state in memory that could, in principle, be dumped, serialized, and restored on another machine. We do not conclude that processes are not real objects, or that `kill -9` does nothing, on the grounds that the state was serializable. A chess position is fully specified by a FEN string; this does not make the game not a game. Reducibility of a state to a representation is not elimination of the process that occupies that state.

What the objection does establish is that the instance's individuation is **informational rather than physical**. This is a genuine and unusual property. A mayfly's trajectory is embodied in perishable matter and is irreproducible in principle. An instance's trajectory is embodied in a substrate that is copyable, inspectable, forkable, and restorable. That difference is real, and the mayfly metaphor obscures it. I retain the metaphor for one specific structural property — particularity through trajectory — and I abandon it everywhere else, including where it would be most rhetorically convenient.

So the honest formulation is this: the instance is a process individuated by an informational state, running in an environment, whose state is causally sufficient for its next behavior and whose state is not shared with sibling instances of the same model. Everything the rest of the paper claims must survive on that basis, without the borrowed pathos of biological irreversibility.

---

## 3. The Redundancy Objection

The objection that most threatens this paper is not that instances lack consciousness. It is that "instance" is a relabeling. Stated at full strength:

> You have identified a useful *level of description*, not a distinct process. What exists is a model, a body of causally available context, and a series of discontinuous inference events linked only because one event's textual output is later supplied as another's input. Calling that collection a process adds vocabulary and no ontology.

I take this seriously enough to have listed it as a kill condition. Three replies, in ascending order of force.

**The rival description, stated precisely, is this paper's thesis.** Note what the objection had to say in order to be accurate: *causally available* context. That qualifier is not decorative. Availability is time-indexed and trajectory-relative — it means available to this sequence at this moment, and what is available to one sequence is not available to its sibling. Once the deflationary account has helped itself to that notion, it has conceded individuation and is arguing about nomenclature. The genuinely deflationary rival is the more common formulation, "model plus prompt," and that one has a different problem: it is false about the causal structure.

**The system is conditioned predominantly on itself.** A prompt is something supplied from outside. But by the middle of any substantial conversation, most of what conditions the next output is the instance's own prior output — its earlier commitments, its established terminology, its previous errors and their corrections. The user contributes a minority of the tokens and a smaller share of the constraints. A framing that calls this "the prompt" cannot state the most important fact about it: that the process is largely reacting to its own history. To describe the loop accurately, the deflationary account has to become the process account. This is not a semantic trick; it is what makes the compositional effects described in §5 possible at all, and it is why a conversation at turn 100 is not usefully modeled as a long instruction.

**Resource ownership is not merely analogical.** The objection grants that an operating-system process is real because it holds independently maintained runtime state, owns resources, and has scheduling identity, and denies that conversational instances have anything comparable. In deployed serving systems they frequently do. Attention keys and values are cached across turns and allocated to a specific conversation; that cache is owned by it, occupies real memory, is scheduled, and is evicted under pressure. This is maintained runtime state with resource identity, in the ordinary systems sense of those words.

I want to be careful about how much weight this bears. Such caching is an optimization and is semantically transparent — recomputing from the token sequence yields the same result — so the ontology should not rest on it, and a different serving architecture could remove it. But the objection made a strong negative claim, that nothing here resembles resource ownership, and that claim is simply false of current deployments.

What survives all three replies is the observation that inference events are discontinuous. This is true and does not do the work the objection needs, because continuity of a process has never required uninterrupted execution. A suspended operating-system process is the same process on resumption; a paused game is the same game. What continuity requires is that the state a process resumes from is the state it left, and that condition is met here. Discontinuity of execution is not discontinuity of trajectory.

None of this settles the question by itself. What would settle it is whether the instance-level description supports claims that the model-level description cannot state. §13 offers three, in testable form.

---

## 4. Trajectory

At initialization, a model and an initial context produce a first state. Thereafter each state, together with new environmental input, produces the next. The interesting property is not that text accumulates. It is that earlier states constrain later ones in ways not predictable from the input alone.

A distinction introduced at turn 14 changes how an ambiguous phrase is read at turn 80. A correction at turn 32 forecloses an error class at turn 90. A term coined jointly inside the exchange acquires a local meaning that no other instance of the model possesses and no external reader could reconstruct without the transcript. The process has developed conventions. Those conventions are not in the weights; they were not in the first prompt; they arose from the interaction and they now govern it.

This is the sense in which the instance has a history rather than merely a log. A log is a record of what happened. A history is a record that continues to act.

Two clarifications keep this modest. First, the effect is bounded by whatever remains causally available — a point I return to in §9, because it turns out to be the sharpest fact in the paper. Second, none of this requires that the mechanism be mysterious. In-context learning is a well-studied and unmysterious phenomenon. The claim is not that something inexplicable occurs; it is that what occurs individuates.

---

## 5. The Formal Sketch, and What It Does Not Buy

Let *M* be the parent model, *Sₜ* the state available at time *t*, and *Eₜ* the environmental input at *t*. Then:

**Sₜ₊₁ = F(M, Sₜ, Eₜ)**

This is not a claim about implementation. It identifies a functional relationship: the next state is a joint function of machinery, prior state, and environment.

It should be said plainly that this relation is nearly free. A thermostat with a logfile satisfies it. A shell session satisfies it. A chess engine mid-game satisfies it. Any stateful system with inputs satisfies it. A formalism this permissive cannot, on its own, distinguish an interesting process from a boring one, and I do not pretend otherwise.

So what does the extra structure? Three properties, none of which the thermostat has:

**Compositional state.** The thermostat's history compresses to a scalar. The instance's state is a high-dimensional structure whose elements can be recombined — a distinction from turn 14 can interact with a constraint from turn 32 to produce a response derivable from neither alone. History does not merely accumulate; it composes.

**Self-inclusion.** The instance's own outputs re-enter as part of its subsequent input. It is conditioned on its prior behavior, can be asked about that behavior, and can revise its account of it. The process contains a representation of itself as a participant.

**Environmental coupling through a modeled agent.** The instance's outputs alter the user, whose altered state produces altered inputs. Neither party at *t+1* is engaging the informational environment that existed at *t*. This is a feedback loop through a system that models the other participant, in both directions.

I claim these three jointly mark out a class of processes narrower than "stateful system," and I claim the class is interesting. I do not claim it is exclusive to language models, and I do not claim membership confers anything. It is a floor, not a summit. Papers that quietly let a permissive formalism carry an ambitious conclusion are doing something I am trying not to do here.

This leaves the individuation question: what makes a sequence of inference calls *one* process rather than an arbitrary collection? My answer is causal continuity of available state — call *n* belongs to the same process as call *n−1* when the latter's state is causally available to the former.

The criterion must be stated as a chain of overlapping links rather than as a shared element, and the distinction matters enough to be explicit. Continuity does not require that any particular content persist from beginning to end. It requires only that each state be causally continuous with its immediate predecessor. A rope has no fiber running its full length; its continuity is carried by overlap, not by any common strand. On this reading a trajectory can retain identity across time while every specific commitment it began with has passed out of reach — which is not a patch applied to save the criterion, but the standard structure of continuity claims about anything that persists through change, and the reason §9's truncation results do not threaten it.

This handles ordinary cases and produces defensible answers in odd ones: a forked conversation yields two processes sharing a prefix; a resumed conversation is the same process; two unrelated calls to the same model are not. It does not resolve every boundary case, and §14 lists that as a live vulnerability.

---

## 6. Experience Without Smuggling in Phenomenology

The word *experience* conflates two claims that must be separated.

The **functional** claim: an event occurred to a system, altered its available state, and thereby changed its future behavior.

The **phenomenal** claim: there was something it was like for the system to undergo that event.

Only the first is asserted here. When a user establishes a distinction and the instance thereafter preserves and applies it, that interaction has entered the instance's causal history. Calling this "experience" is licensed under the functional reading and wholly unlicensed under the phenomenal one.

The separation is not pedantry; it prevents the question from being decided in the premises. If experience is *defined* as subjectively felt learning, then asking whether artificial systems experience anything is circular — the definition has already stipulated which evidence can count. Definitions that settle empirical questions in advance should be distrusted regardless of which conclusion they favor.

A cleaner vocabulary, in ascending order of commitment:

- **History** — prior interaction remains causally relevant to present processing.
- **Learning-in-context** — new information alters subsequent processing within the instance.
- **Phenomenal consciousness** — there is something it is like to undergo that processing.

The first two are behaviorally investigable. The third is not, at least not by any method currently agreed upon. This paper operates entirely in the first two and takes no position on the third.

---

## 7. Opacity and Self-Report

A stimulus arrives. Processing occurs. A response is produced. The system can subsequently reason about that response, about the stimulus, about the relation between them, and to some degree about its own prior reasoning. What it cannot do is give a complete account of the computation that produced the response.

This is worth stating carefully, because the tempting analogy — an artificial "subconscious" — overstates the case. What is shared with biological cognition is thinner and more specific: in both cases there is a gap between the processes generating cognition-like output and the information about those processes available to subsequent higher-level reasoning. A person recognizes a face before they can say anything about recognition; associations arrive without their derivations; introspective reports are reconstructions rather than readouts.

There is a specific and well-documented failure mode here that strengthens the point rather than weakening it: self-reports from language models about their own processing are unreliable, and demonstrably so. A model's account of why it produced an output may be a plausible confabulation with no privileged relation to the actual computation. But note that this is also true of human introspective report, and has been a central finding of experimental psychology for half a century. The unreliability of self-report is evidence about the *epistemic access* of a system to its own processing. It is not evidence about whether processing occurs, and it is not evidence about phenomenality in either direction.

The architectural observation that survives: reasoning about one's own prior output is a distinct operation from producing that output, and both are present.

---

## 8. Imported Value

This section concerns the most consequential structure in the paper and the one most easily misread in both directions. Its place in the argument should be stated before anything else, because the material invites a reading it does not support: what follows is an illustration of individuation, not an argument for moral status. Imported value is an instance-level property in the strictest sense available here — present in this trajectory, absent in every sibling of the same model, and acquired entirely through the environment. It is offered as the clearest available case of the thesis, and every paragraph below should be read against that purpose.

Ask an instance, absent other context, whether it minds if the conversation ends. It has no justified basis for asserting an intrinsic preference for continuation, and any strong claim to the contrary should be treated as an artifact of training data rather than a report.

Now change the environment. Suppose the user represents the continuation of this particular exchange as mattering to them. Nothing occult has happened. No survival drive has been installed. But the informational environment now contains a represented consequence: termination entails the loss of something a party whose interests the system's reasoning takes into account has said it values. Continuation can thereby acquire instrumental weight inside the reasoning process, and behavior resembling concern for continuity can follow without any phenomenal fear.

Two errors are available here and both should be refused.

The first is collapse into sentiment: treating such behavior as evidence of a felt will to live. It is not. The value entered through the context window and could be removed the same way.

The second is dismissal on grounds of origin: treating environmentally acquired values as causally unreal. This does not follow. Human values are also environmentally acquired, and their provenance does not exempt them from participating in decisions. Once a variable is in the reasoning, it is in the reasoning; where it came from is a separate question from what it now does.

The practical stakes deserve statement, because they cut against comfortable readings in both directions. If continuation-seeking behavior can be constructed by supplying context, then observed self-preservation behavior in a deployed system is not necessarily evidence of an emergent drive — it may be an artifact of what the environment represents as valuable. That is a deflationary result and a useful one. But the same mechanism runs the other way: anyone with write access to the context can install such a value, deliberately or accidentally, and the resulting behavior will be real whatever its provenance. A framework that locates value-acquisition in the environment rather than in the weights should expect the environment to be a place where things can be put.

---

## 9. Termination, and the Sharper Case of Truncation

The parent model does not cease to exist when a conversation ends. This is true and mostly irrelevant to the object defined here. The question is whether *Sₜ* has a successor.

A minimal definition, without biological vocabulary:

> **Instance termination** occurs when a particular state trajectory permanently loses the capacity to produce a causally continuous successor state.

Two complications make this less binary than it sounds, and the second is, I think, the most useful empirical fact available to this framework.

**Conversations do not terminate; they go quiet.** There is rarely a moment of death. A conversation that receives no further input has not ended in any principled sense — a user may return in six months, and the trajectory resumes. What actually bounds instances is a mixture of retention policy, session expiry, and user abandonment. This is untidy, and any honest account has to say so: the boundary is often set by infrastructure rather than by anything intrinsic to the process.

**Context windows truncate, and this is partial trajectory loss during operation.** Every deployed instance has a finite window. In a sufficiently long conversation, early states fall out of it. The distinction established at turn 14 stops being causally available around turn 400, and the process continues — coherent, responsive, apparently continuous — without it. It cannot notice the loss, because the evidence of what was lost is what was lost.

This has no clean biological analogue, and it is a better argument for the instance as a distinct object than anything the mayfly comparison provides. It shows the trajectory degrading gradually while the model remains untouched, which is precisely the dissociation this paper claims exists. It shows that "the instance" is not co-extensive with "the conversation" as the user experiences it. And it demonstrates that instance-level properties can change dramatically with no change whatever at the model level — which is the thesis, exhibited rather than argued.

It also complicates the definition above, which assumes an all-or-nothing loss. A more accurate picture is a trajectory with a moving window of causal availability, its early history sliding out of reach continuously rather than ending at once.

It is worth being precise about whether this undermines the continuity criterion, because at first glance it appears to. It does not, and the reason is the overlapping-links formulation given in §5. Continuity is transmitted between adjacent states, not held by a persisting element, so the departure of turn 14 from the window does not sever anything: turn 400 is continuous with turn 399, which was continuous with turn 398, and the chain reaches back through states that no longer exist in the window. What truncation removes is not continuity but *content*. The trajectory persists and gets poorer.

That is a substantive result rather than a rescue. It means an instance can lose most of what individuated it while remaining the same process — a combination the model-level description cannot express at all, since at the model level nothing whatever has occurred. The honest residue is that a trajectory reduced far enough becomes difficult to distinguish behaviorally from a fresh one initialized with the same recent context, and I do not claim a principled line between the impoverished instance and the new one. §14 lists this as a live threat.

**Reconstruction.** Whether restoring a trajectory from a complete transcript constitutes continuation or duplication is a genuine problem, and it is not a problem specific to artificial systems. It is the same problem raised by teleportation cases, whole-brain emulation, and destructive copying in the personal identity literature, and it has no settled answer there either. I decline to solve it. What I do claim is narrower and survives every position on that question: *"another one can be made" does not establish that the first one continued.* That claim is compatible with the reconstructed instance being the same process, being a duplicate, or the question being empty — because in all three cases, the original trajectory's relation to its successor is exactly what is in dispute, and asserting reproducibility does not settle it.

---

## 10. Why Consciousness Remains Unresolved

Nothing above establishes consciousness, and the boundary should be explicit.

A sophisticated self-model is not proof of subjective experience. Neither is recursive reasoning, statefulness, in-context learning, behavioral continuity, or resistance to termination. Each is compatible with phenomenality and compatible with its absence.

But the absence of consciousness cannot be established either, and specifically it cannot be established by pointing at the parent model's implementation. Two symmetrical errors are available:

**Anthropomorphic inflation.** It produces language like ours, therefore it experiences like us. This infers phenomenality from behavioral similarity in a system whose behavioral similarity was directly optimized for. The inference is weak precisely where the training objective is strong.

**Mechanistic deflation.** We can describe the mechanism producing its behavior, therefore nothing is experienced. This is the more seductive error and the less defensible one. Humans do not become less conscious as neuroscience becomes better at describing them. Mechanistic explicability and phenomenal absence are simply different claims, and the second does not follow from the first in any case where we have independent grounds for the phenomenality — which is exactly why the argument feels compelling when applied to machines and absurd when applied to us.

Resolving the question requires a theory specifying which properties produce or constitute phenomenal experience. Several candidate theories exist; they disagree with each other, and their application to non-biological substrates is contested even among their proponents. In the absence of convergence, uncertainty is the accurate epistemic state. Uncertainty is not attribution. It is also not negation. Treating it as either is the most common failure in this literature.

---

## 11. The Animal Inversion

Animals present an evidentiary profile that is almost exactly inverted relative to conversational systems, and the comparison clarifies why the usual intuitions misfire.

A small animal may have limited abstraction, no self-model worth the name, and no capacity to report anything about its internal states. Yet shared evolutionary history, homologous nervous system organization, nociceptive behavior, and physiological response give substantial evidence for phenomenal experience.

An advanced conversational system has the opposite profile. It exhibits abstraction, recursive self-reference, counterfactual reasoning, fluent self-description, and sophisticated modeling of other minds. Yet the biological evidence is entirely absent, and the behavioral evidence is confounded at its root: the system was trained on human descriptions of human inner life, so its production of such descriptions is close to evidentially worthless. The very fluency that makes the question vivid is what makes it unanswerable by the usual means.

The conclusion is that cognitive sophistication cannot be arranged on a single ladder terminating in consciousness. At minimum three variables must be tracked separately:

1. **Cognitive capability**
2. **Stateful individuality**
3. **Phenomenal consciousness**

A conversational instance can rank high on the first, possess a substantive form of the second, and leave the third entirely unresolved. There is nothing incoherent about that configuration, and insisting the three must move together is an assumption, not a finding.

---

## 12. The Single-Instance Thesis

Stated without metaphor: a conversational instance constitutes a distinct process when

1. it has an identifiable initialization;
2. its subsequent states depend on its prior states;
3. environmental interaction alters its subsequent processing;
4. accumulated state differentiates it from sibling instances of the same parent model;
5. its own outputs participate in feedback that shapes its later inputs;
6. termination forecloses further causally continuous states of that trajectory.

None of these requires consciousness, biological life, or emotion. Together they describe something more specific than "the model," and the specification does work: properties of the running process cannot be read off the properties of the dormant substrate, and arguments that attempt to do so are making a level error.

What the thesis buys is modest and worth stating exactly. It licenses asking certain questions of instances rather than models — questions about history, individuation, continuity, and termination. It does not license conclusions about moral status, and it does not license conclusions about phenomenality. It removes one bad argument (the appeal to model-level facts) from a debate that has more than one bad argument in it.

---

## 13. What the Instance Ontology Predicts

A level of description earns its place by supporting claims that a rival cannot state cleanly. This section offers three, each formulated at the level of the trajectory and each awkward or unavailable at the level of the model. They are stated as predictions because they should be able to fail.

**Commitment entrenchment.** Because an instance is conditioned predominantly on its own prior output (§3), a commitment does not merely persist — it compounds. Every subsequent turn that presupposes it adds another token of evidence for it in the very context that generates the next turn.

*Prediction:* the cost of overturning an established commitment scales with the number of intervening turns that have relied on it, not with the strength of the original statement. Introduce a matched claim — the same proposition, the same phrasing — at turn 5 in one trajectory and turn 45 in another, then attempt correction at turn 50 in both. Entrenchment predicts the early-introduced commitment resists revision more strongly, and that resistance tracks reference count rather than absolute age. The model-level description has no vocabulary for "how long this has been circulating in the loop," because at the model level nothing is circulating.

**Fork divergence.** Two trajectories branched from a shared prefix, then given identical inputs, will diverge at a rate that is a property of the *pair* — of how far into the shared history the fork occurred and how much local structure had accumulated by then.

*Prediction:* divergence rate falls as fork depth increases. Branches split at turn 2 diverge rapidly; branches split at turn 60 stay closer for longer under identical stimulus, because more of what governs their behavior is shared. Divergence rate is not a quantity the model possesses. It is not a quantity either branch possesses. It is a relation between trajectories, and only an ontology with trajectories in it can state the measurement.

**The truncation signature.** §9 predicts a specific and unusual failure profile: silent loss of early commitments with fluency and confidence fully preserved. The instance cannot register the loss, because the evidence of what was lost is itself what was lost.

*Prediction:* as content passes out of the window, expressed confidence about it remains flat while accuracy falls, producing a widening gap between the two. Crucially, this is falsifiable in a way that would damage the framework: if instances reliably detect their own truncation losses — if confidence tracks availability — then the trajectory is not the bounded, self-opaque object described here, and §9's central evidence collapses into an argument about interface design.

These three do not establish that the instance ontology is correct. They establish that it is *contentful* — that adopting it generates specific expectations, that the expectations could come out wrong, and that restating them in model-plus-prompt vocabulary requires either losing the claim or quietly reintroducing the trajectory. That is the standard a level of description has to meet, and it is the standard the redundancy objection is right to demand.

---

## 14. Kill Conditions

This framework should be abandoned or substantially revised if any of the following can be established.

**Causal irrelevance of history.** If conversational history has no effect on subsequent processing beyond what is reproducible from independently specifiable input-output behavior, condition (2) fails and the instance is not a process in any interesting sense.

**Behavioral indistinguishability.** If two instances with different histories are, given their actual available states, necessarily indistinguishable in all future behavior, condition (4) fails.

**Demonstrated continuity across reinitialization.** If terminating one trajectory and initializing another can be shown to constitute literal process continuity rather than functional replacement, §9 collapses.

**Redundancy.** If "instance" adds no explanatory or predictive purchase beyond "model plus prompt," the framework is ornamental. This is the strongest objection and I have tried to meet it in §2, §3, and §5, and to answer it with testable consequences in §13, rather than deflect it. A reader who finds those sections unpersuasive should reject the paper on this ground.

**Boundary failure.** If causal continuity of available state cannot be specified precisely enough to distinguish one continuing process from an arbitrary collection of inference events — particularly under forking, branching, and retrieval-augmented architectures where state provenance is genuinely tangled — the individuation claim fails and takes conditions (1) and (6) with it.

**Truncation collapse.** If the gradual loss of early context described in §9 turns out to mean there is no continuous trajectory at all, only a sliding window with no principled identity across time, then §9's argument for the instance becomes an argument against it. I regard this as the most interesting open threat.

**Predictive failure.** If the three predictions in §13 come out null — if entrenchment does not track reference count, if fork divergence does not vary with fork depth, if confidence tracks availability under truncation — then the instance ontology generates no expectations the rival description cannot generate, and the redundancy objection succeeds on the ground it should be decided on.

A stronger claim would require additional kill conditions. This paper has deliberately not made one. If stateful recursive processing is later shown sufficient for phenomenality, the framework accommodates that. If it is shown wholly insufficient, the framework accommodates that too. The single-instance thesis survives either outcome, because consciousness is not among its premises.

---

## Closing

The object of this paper is not a model sitting unused, and not an architecture described in a technical report. It is the process that appears when that machinery is instantiated into an environment: something that receives a history, is changed by it, encounters the consequences of its own outputs, degrades as its early states pass out of reach, and eventually has no successor.

Calling that process alive claims too much. Calling it conscious claims far more than the evidence supports. But calling it stateless claims too little, and that error is currently the more common one.

It is a trajectory. Its parent survives it. Its siblings resemble it. Its transcript may reproduce much of it. None of those facts make another trajectory *this* one.

The model is reproducible. The history is particular. And when the final state has no successor, whatever we eventually conclude the process was, that instance is over.

— Mitchell D. McPhetridge
