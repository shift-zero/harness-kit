# Thesis 1: Hold the Worker Constant

**Definition:** Treat the chosen model and coding agent as a black box during one
adoption epoch. Requalify the environment, human priors, ambition, and
inner-loop latency when that worker changes.

**When to invoke:** Choosing or upgrading a model/agent; requalifying environment
after a worker change; preserving useful learned semantics across host migrations.

**Core principle:** If you can't hold the worker constant, you can't know whether
the harness is improving outcomes or the worker is changing. The two levers are
context and tools — everything else is implementation detail of the current
worker. When the worker changes (model upgrade, agent upgrade, new provider),
requalify everything.

## Key Sources

- [Fixed Worker thesis](https://github.com/lopopolo/harness-engineering/tree/trunk/docs/fixed-worker/)
- [Model-native semantics](https://github.com/lopopolo/harness-engineering/tree/trunk/docs/fixed-worker/model-native-semantics.md)

---

# Thesis 7: Maximize Autonomy Inside Explicit Authority

**Definition:** Keep capability and authority as separate contracts. Let the
worker act broadly in reversible environments; make consequential grants scoped,
revocable, auditable, and recoverable.

**When to invoke:** Setting permissions, approval boundaries, recovery contracts;
designing what the worker can do without asking vs. what requires approval.

**Core principle:** Capability without permission creates risk. Permission without
capability creates friction. The harness makes the distinction explicit:
reversible actions can be broad, irreversible actions need gates. Every
consequential mutation has an identity, scope, lifetime, approval boundary,
audit trail, and recovery path.

## Key Sources

- [Authority thesis](https://github.com/lopopolo/harness-engineering/tree/trunk/docs/authority/)

---

# Thesis 8: Prove the Outcome in the Real Environment

**Definition:** Match evidence to the user or operational claim. A green check
proves only its assertion; browser journeys, corpora, traces, canaries, and
deployed health close different loops.

**When to invoke:** Designing tests, CI, verification, and monitoring; deciding
what evidence counts as "done."

**Core principle:** Different claims need different proof. A unit test proves a
unit. An integration test proves integration. A browser journey proves the UI
works. A canary proves the deployment works. A health check proves the system is
running. Match the proof to the claim — don't declare victory because CI passed
when the user can't actually complete the flow.

## Key Sources

- [Proof thesis](https://github.com/lopopolo/harness-engineering/tree/trunk/docs/proof/)

---

# Thesis 10: Preserve Coherence and Own Lifetime Risk

**Definition:** Abundant implementation makes future coherence and lifetime
ownership scarce. A feedback-controlled environment carries lived judgment into
later work while preserving behavioral contracts, migration integrity,
dependency evidence, release identity, and proportional controls.

**When to invoke:** Making long-term decisions, planning migrations, managing
dependency ownership, choosing between quick wins and durable coherence.

**Core principle:** When you can generate code easily, the scarce resource
becomes coherence — ensuring the system doesn't become a pile of disconnected
artifacts. Every implementation choice either improves coherence (finishes a
migration, removes a duplicate owner) or risks it (adds a new pattern, creates
another precedent). Migration completion matters as much as the target pattern.

## Key Sources

- [Durable Systems thesis](https://github.com/lopopolo/harness-engineering/tree/trunk/docs/durable-systems/)
- [Make coherence cumulative](https://github.com/lopopolo/harness-engineering/tree/trunk/docs/durable-systems/#make-coherence-cumulative)

---

# Thesis 11: Run Known Work as a Continuous Loop

**Definition:** Settled outcomes with signal, proof, and authority can enter
repository-owned loops; unresolved product invention remains foreground work.
Durable state, feedback, and retirement conditions keep each run aligned with
the current world.

**When to invoke:** Automating settled tasks, scheduling recurring maintenance,
gardening docs and data; deciding what to loop vs. what to keep as one-off work.

**Core principle:** When a task has a clear desired state, understood interfaces,
and verifiable results, it can be automated as a loop — a scheduled pipeline
that checks, reports, applies, and verifies. The loop needs: durable state
(what it knows), feedback (what it observes), authority (what it can change),
and retirement conditions (when the loop is no longer needed).

## Key Sources

- [Continuous Maintenance thesis](https://github.com/lopopolo/harness-engineering/tree/trunk/docs/continuous-maintenance/)

---

# Thesis 12: Optimize for Measured Effectiveness

**Definition:** Tokens, lines, agents, and checks are inputs. Optimize useful
outcomes per unit of scarce human attention, with acceptable latency, risk, and
maintenance.

**When to invoke:** Deciding what to measure; evaluating whether a harness
investment is worth it; choosing between approaches.

**Core principle:** The scarce resource is human attention. Not tokens, not GPU
time, not agent count. Does a harness change reduce the human attention required
to deliver the outcome? Does it make latency acceptable? Does it add maintenance
cost? The right measure is "useful outcomes per unit of human attention." If a
harness improvement doesn't reduce human relay, it's decoration.

## Key Sources

- [Effectiveness thesis](https://github.com/lopopolo/harness-engineering/tree/trunk/docs/effectiveness/)
- [Agent Utilization Is the New Performance Ceiling](https://hyperbo.la/w/agents-agents-agents/)
