# Thesis 4: Route Context Just in Time

## Summary

Keep a large navigable knowledge store and a small active working set. Give the
worker a map that tells it what kind of context exists and where to find it, then
let the task pull in the next relevant slice. Don't preload everything.

## Core Argument

**Disk is an infinite context sink.** Externalize state, inspect a bounded
preview, and use code to select the rest. Larger context windows reduce capacity
pressure, but attention, retrieval quality, and conflicting guidance remain
scarce.

**The two-part context economy.** Place nonfunctional requirements where they
can be pulled into context, then minimize the context required to apply them
well. Domain modeling gives each requirement a durable owner and representation.
Just-in-time routing selects the relevant slice when a task reaches the decision
it governs.

**Use AGENTS.md as a map, not a manual.** A root guide should contain: what the
repo is, the operating loop, a small set of task classes, and links to deeper
docs. The canonical essay describes a monolithic agent manual that grew too large
to be useful; a short table of contents with linked design docs fixed it.

**Deliver context in three phases:**
1. **Grounding** — Terse map: task class, relevant architecture, critical journeys
2. **Messy middle** — Let code, tool output, test failures, logs reveal context
3. **Review and landing** — Reapply criteria, proof, delivery policy at the end

**Skills teach; runbooks preserve.** A skill teaches an approach to the job.
A runbook is a versioned contract for repeatable work with preconditions, steps,
safety boundaries, evidence, escalation, and rollback.

## Key Sources

- [Route Context Just in Time (full thesis)](https://github.com/lopopolo/harness-engineering/tree/trunk/docs/just-in-time-context/)
- [Disk is an infinite context sink](https://x.com/_lopopolo/status/2042702983893229946)
- [Deterministic context stuffing fails](https://x.com/_lopopolo/status/2062966895876215172)
- [AI Native DevCon talk — three phases of context delivery](https://tessl.io/registry/ainativedev/aidevcon-2026-ldn/0.100.8/files/talk-lopopolo-harness-engineering/transcript.md)

## Actionable Checklist

- [ ] AGENTS.md is a map (short root, linked details), not a 1000-page manual
- [ ] The operating loop is documented and concise
- [ ] Task classes are enumerated with links to relevant docs
- [ ] Context arrives in phases: grounding → exploration → review
- [ ] Skills teach approaches (not imperative scripts)
- [ ] Runbooks preserve repeatable workflows (with preconditions, steps, rollback)
- [ ] No deterministic context stuffing that assumes everything fits
- [ ] Routes are tested in fresh sessions (can a new agent find what it needs?)
- [ ] Stale routes are removed or tombstoned

## How Zero Applies This

Zero's `.hermes.md` and `SOUL.md` are the root guide. They should be a MAP, not
a manual. Key docs (like this thesis) live in linked files loaded on demand.
The operating loop ("read context → inspect → name decision → act → verify")
should be explicit. Skills (harness-kit, find-your-level, etc.) are tools taught
at the moment of need — loaded by name, not preloaded.
