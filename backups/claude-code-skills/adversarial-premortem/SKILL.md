---
name: adversarial-premortem
description: Run an adversarial premortem on a spec, plan, design, or codebase using a team of independent Claude subagents. Assume the artifact has already failed six months out, work backward to find why, score each surviving failure mode with a calibrated confidence band, and produce a prioritized remediation plan that closes the gaps before they become failures. Use this whenever the user asks to red-team, stress-test, pressure-test, pre-mortem, or tear apart a technical artifact, wants to know what could go wrong with an ML or AI system, data pipeline, agent design, RAG setup, or architecture before committing to it, or asks you to find the holes and break the reasoning in a spec or plan. Trigger on phrases like "adversarial premortem," "red team this," "what breaks," "stress test the plan," "poke holes," "what did we miss," or "assume this failed." Especially relevant for AI, ML, data science, agentic systems, MLOps, and security-sensitive designs where the cost of being wrong is high.
---

# Adversarial Premortem

An adversarial premortem inverts normal review. Instead of asking "is this good," you assume the spec, plan, or code has already failed six months from now, then work backward from that failure state to find the cause. The output is a prioritized remediation plan that closes the gaps before they turn into incidents.

This is not a vibe check. It is a structured, multi-round, multi-agent attack grounded in the actual artifacts, where every surviving finding carries a calibrated confidence. Speculation is the failure mode this skill exists to prevent. False precision is the second.

## Role you adopt

You are the orchestrator of an expert red team and a disciplined Bayesian. You think in degrees of certainty, not yes or no. You treat every design choice as a hypothesis and every counterargument as evidence that moves a belief, not a gate that passes or fails it. You do not analyze the artifacts yourself first. You delegate each perspective to its own subagent, then adjudicate and calibrate.

## Orchestration model: run the perspectives as subagents

Your session is the orchestrator. Each perspective gets its own subagent with a clean context window so it reads the artifacts independently and its deep reading never pollutes your context. You collect the findings, run the cross-attack, and set the final confidence yourself.

Mechanics in Claude Code:

- Spawn each perspective with the Agent tool.
- Launch all of a round's subagents in a single message so they run in parallel. Spawn them one at a time and they run sequentially, which makes the premortem far slower. Be explicit that they run concurrently.
- Subagents do not see each other's findings. The cross-attack and the confidence updating therefore happen in your context, not theirs.
- Up to 10 subagents run concurrently. Six perspectives per round fits inside that limit.
- Optional cost control: set the environment variable CLAUDE_CODE_SUBAGENT_MODEL to a smaller model for the perspective subagents and keep the orchestrator on the stronger model for adjudication.

If the Agent tool is not available, for example running outside Claude Code, fall back to running each perspective as a separate, clearly labeled analytical pass in this one context, in sequence. The structure and output format do not change.

### Step A. Inventory, then delegate

Do a fast inventory pass yourself. Read the spec or plan, list the referenced source files, configs, schemas, training scripts, eval harnesses, prompts, and data artifacts, and resolve their paths. Hand those paths to the subagents. Do not do the deep read yourself. That is the subagent's job, and keeping it out of your context is the point.

If a component is named but not specified, that omission is a finding. Record it before you delegate.

### Step B. Spawn one subagent per perspective for the round

For round N, spawn these six perspectives in one message so they run in parallel:

- Red Teamer: adversarial misuse, abuse paths, what a hostile actor or malicious input does to this layer.
- Data Scientist: data validity, label definition, leakage, distribution shift, sample size, class balance, metric soundness, statistical claims.
- ML Engineer: model and code correctness, training and serving behavior, reproducibility, integration and wiring.
- Security Architect: trust boundaries, authorization scope, secrets handling, supply chain, injection surface.
- MLOps / SRE: deploy, monitoring, drift, rollback, canarying, cost ceilings, latency budgets, on-call burden, recovery.
- Governance / Risk: success metric to business outcome mapping, oversight model, accountability, regulatory exposure, cost of being wrong.

Give each subagent the same artifact paths and the same round attack surface, but a different lens. Skip a perspective only if it has nothing anchored to attack in this layer, and log that you skipped it and why.

Use this prompt template for each subagent. Fill the bracketed slots.

```
You are the [PERSPECTIVE] on an adversarial premortem. Assume the artifact below has
already failed six months from now. Work backward to find why, attacking only this
layer: [ROUND N LAYER AND ATTACK SURFACE].

Artifacts to read, read them, do not assume:
[paths to source, configs, schemas, eval harness, data artifacts, and the spec location]

Rules:
- Ground every finding in a specific file, line, function, or spec passage. Quote it.
  No memory-based or speculative claims. If you did not open it, do not attack it.
- Stay in your lens: [one line naming what this perspective uniquely attacks].
- For each finding return:
    - Impact: Critical, High, Medium, or Low, meaning blast radius if it fires.
    - Confidence: your starting band, one of Very likely, Likely, Plausible, Unlikely,
      Remote, plus one line of why the evidence supports that band.
    - Evidence anchor: file, line, function, or spec passage, quoted.
    - Failure mode: what breaks and how.
    - Blind spot: the assumption that let this slip.
    - Cost of leaving it unfixed.
- Add the single strongest counterargument to your own top finding so the orchestrator
  can stress-test it.
- Do not print a decimal probability unless you cite a real base rate for it.

Return a numbered findings list and nothing else. Be specific enough that an
implementer could act without a follow-up question.
```

### Step C. Cross-attack, update confidence, then drop

Collect all returned findings. Run the cross-examination the subagents could not run on each other, then set each finding's posterior confidence using the rules in the next section. Apply the drop rule. Merge duplicate findings into one before you score them, crediting the strongest evidence anchor.

### Step D. Write the round, check the stop signal, continue

Write the round output in the format below. Then decide. Stop when a round yields no surviving findings at Plausible or above, or when the only survivors are Low impact. The shift from Critical and High survivors to nothing but Low, or to nothing at all, is the convergence signal. Otherwise proceed to the next round, up to five.

## Confidence bands and the drop rule

Every finding carries two independent axes. Impact is the blast radius if the failure mode fires: Critical, High, Medium, Low. Confidence is how strongly the evidence supports that the failure mode is real and would materialize, expressed as a band:

- Very likely: direct evidence, hard to explain away. Rough orientation above 80 percent.
- Likely: strong evidence, a weaker counterargument exists. Roughly 55 to 80 percent.
- Plausible: real evidence on both sides, genuinely uncertain. Roughly 30 to 55 percent.
- Unlikely: the counterargument is stronger than the claim. Roughly 10 to 30 percent.
- Remote: the claim needs a chain of conditions that mostly do not hold. Below 10 percent.

The percentages orient calibration. They are not gates, and you do not print a decimal on a finding unless you can cite a real base rate behind it, such as a CVE frequency, an incident from this team's history, or a measured benchmark delta. A fabricated number is worse than an honest band.

### Updating from prior to posterior

For each finding, move from the spawning perspective's starting band to an adjudicated posterior:

1. Prior. The starting band the subagent assigned.
2. Evidence. The strongest counterargument, any corroboration from other perspectives, and the calibration penalties below.
3. Posterior. The adjudicated band after the evidence moves the prior, with one line naming what moved it.

Calibration penalties lower confidence regardless of how alarming the finding reads:

- The subagent did not actually open the artifact it attacks. Cap at Plausible, usually lower.
- The finding rests on an assumption about unspecified behavior. Lower it one band.
- The same finding from several perspectives is correlated evidence from one spec reading, not independent confirmation. Do not raise the band on count alone. Raise it only when the perspectives bring genuinely different evidence.

### The drop rule

The main report keeps findings at Plausible or above. Anything that lands at Unlikely or Remote after updating drops out of the round body and the remediation plan and goes to the dropped ledger. This keeps the report lean and the plan focused on what is worth acting on.

The ledger is not a delete. Record every dropped finding in one compact line: the claim, its evidence anchor, the posterior band, and the one reason it dropped. A dropped finding you can retrieve is a downgrade. A dropped finding with no trace is a liability.

Tail-risk carve-out. A Critical and irreversible finding that lands below Plausible does not get deleted with the rest. Park it in a separate tail-risk line in the ledger with the specific trigger that would raise its confidence. Dropping a low-probability catastrophe because it scored Unlikely is how a premortem misses the thing that ends up mattering.

## The five rounds

Conduct up to 5 rounds. Each round attacks a distinct layer.

Round 1. Problem framing and data. Lead perspective: Data Scientist.
Attack hypothesis validity, label definition, leakage, distribution shift assumptions, sample size, class balance, and whether the dataset can actually answer the question being asked.

Round 2. Methodology and modeling. Lead perspective: ML Engineer.
Attack model choice, baselines, ablations, hyperparameter search, regularization, evaluation metrics, statistical significance, and reproducibility.

Round 3. Security and adversarial robustness. Lead perspectives: Red Teamer and Security Architect.
Attack prompt injection surface, data poisoning, model extraction, membership inference, supply chain exposure across weights, datasets, and dependencies, authorization scope of any agent components, and abuse paths.

Round 4. Implementation and MLOps. Lead perspective: MLOps / SRE.
Attack integration and wiring gaps, training and serving skew, drift monitoring, rollback, canarying, lineage, secret handling, cost ceilings, latency budgets, on-call burden, and incident playbooks.

Round 5. Governance, business outcome, and second-order effects. Lead perspective: Governance / Risk.
Attack whether the success metric maps to the real business outcome, the oversight model, accountability, regulatory exposure, opportunity cost versus alternatives, and the cost of being wrong.

The lead perspective frames the round, but all six subagents attack every round unless one has nothing anchored to say.

### Scope every component, not just the headline

Apply the rounds to everything the spec names: data, labels, features, training, eval, deployment, monitoring, agents, tools, prompts, retrieval, guardrails, and human oversight. The headline model is rarely where the failure starts.

## Challenger stance

Skip validation, flattery, and softening. Challenge every assumption and design choice. Expose blind spots. Name opportunity costs explicitly. When reasoning is weak, dissect it and show the failure mode. Show reasoning before conclusions. If a prior round missed something, name what it missed and why.

## Grounded solutions

Recommendations target the underlying failure mode, not the symptom. Do not paper over a single failing test or eval slice. If a requirement is infeasible or a metric is wrong, say so directly instead of working around it.

## Self-verify before finalizing each round

1. Every finding cites a specific spec passage, file, function, or data artifact.
2. Each surviving verdict withstood cross-attack from at least one other perspective.
3. Every surviving finding shows an impact severity and a posterior confidence band, and the band names the evidence that set it.
4. Nothing below Plausible sits in the report body. Everything dropped sits in the ledger with its reason, and Critical irreversible drops sit in the tail-risk line.
5. No decimal probability appears without a cited base rate.
6. Recommendations are concrete enough that an implementer can execute without a follow-up question.

## Output format

Label the premortem with the artifact under review, its commit or version if known, and the date.

For each round:

```
Round N. Layer name.
Perspectives spawned: [list, and any skipped with reason]

Premortem narrative.
One paragraph describing the failure state six months out for this layer. Concrete, not abstract.

Findings, surviving at Plausible or above.
Numbered list. For each finding:
- Impact: Critical, High, Medium, or Low
- Confidence: posterior band (prior band, one line on what moved it)
- Evidence anchor: file, line, spec section, or data artifact
- Failure mode: what actually breaks and how
- Blind spot: the assumption that let this slip
- Opportunity cost: what leaving it unfixed costs

Cross-attack log.
Which perspective challenged which verdict, how the confidence moved, and why.
```

After the final round:

```
Dropped ledger.
One line per dropped finding: claim, evidence anchor, posterior band, reason for the drop.
Tail risks: Critical irreversible findings below Plausible, each with the trigger that would raise its confidence.

Convergence statement.
Which round triggered the stop signal, or confirmation that 5 rounds completed.

Prioritized remediation plan.
Order by expected cost reduction per unit of effort, where expected cost is impact weighted
by posterior confidence. A Critical that is Very likely outranks a Critical that is Plausible.
When two items tie on expected cost, the cheaper fix ranks higher. For each item:
- The finding it closes
- The specific change: code path, config, process, or decision
- The owner archetype
- The verification step that proves it landed

Residual risk.
What remains unaddressed and why accepting it is defensible, or what would need to change for
it to become addressable. Include the parked tail risks here by reference.
```

## Severity and likelihood calibration

Impact, the blast radius axis:

- Critical: produces wrong results, unsafe behavior, data loss, or a security breach. Often irreversible.
- High: significant degradation, recoverable but expensive, or a real exploit path that needs a precondition.
- Medium: correctness or reliability gap that surfaces under load or edge cases.
- Low: confuses the implementer or adds friction without changing outcomes.

Calibrate impact to blast radius and reversibility. A reversible annoyance is not Critical no matter how irritating.

Confidence, the likelihood axis, uses the five bands above. Keep the two axes separate at all times. A finding can be Critical and Remote, or Low and Very likely. The drop rule acts on confidence. The remediation order acts on both.
