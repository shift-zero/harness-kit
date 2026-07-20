# Thesis 9: Turn Feedback Into Infrastructure

## Summary

Feedback compounds when a team converts recurring corrections into the
environment that shapes the next run. Reviews, interventions, failures,
incidents, and user responses show where agents struggle and where people still
relay context, evidence, or authority. Move stable lessons into their earliest
durable owner before they compound.

## Core Argument

**Collect observable signals.** Preserve the prompt, tool calls and output, diff,
checks, review, runtime evidence, human interventions, and accepted or rejected
result. Different sensors reveal different parts of the system.

**Recover the governing failure class.** A correction to one named line can leave
every sibling defect intact. Treat recurring steering as a systems question:
reconstruct the promised outcome and observed failure, locate the earliest
boundary that could have prevented it, search for other instances governed by
the same principle, choose an intervention that covers the class.

**Learn MLD: Mistakes, Learnings, Desires.** Agent-emitted telemetry for the
harness builder. Treat it as a sensor: corroborate self-reports against the
trajectory before promoting them. MLD files are for the agent builder, not for
the agent's own retrieval.

**The steering-to-validator progression:**
1. Prompt adjustment and reroll (discovery phase)
2. Routing doc, runbook, or skill (stable knowledge needs a place)
3. Reviewer or evaluation (qualitative judgment)
4. Type, API, or domain tool (correct use is natural)
5. Lint, test, or policy check (deterministic invariant)
6. Architecture or migration (wrong owner or dependency direction)

**Promote the lesson into the smallest durable owner.** Nuance after overfit:
add nuance only when a coarse instruction starts to overfit.

**Close the loop on later runs.** Remove context whose effect doesn't survive
ablation. Rerun comparable tasks with the worker held constant.

## Key Sources

- [Turn Feedback Into Infrastructure (full thesis)](https://github.com/lopopolo/harness-engineering/tree/trunk/docs/feedback/)
- [The steering-to-validator progression](https://tessl.io/podcast/109/)
- [Sentinel-error example](https://x.com/_lopopolo/status/2054027190967349685)
- [The no-await-in-loop migration](https://hyperbo.la/w/production-function-changed/)
- [Code Is Free (talk with Paul McMillan)](https://www.youtube.com/watch?v=U2O14Jd3MBU&t=395s)

## Actionable Checklist

- [ ] Review comments, interrupted runs, and failures are captured as signals
- [ ] Recurring corrections are traced to their governing failure class
- [ ] Each stable lesson has the smallest durable owner (prompt → doc → skill → type → lint → architecture)
- [ ] Nuance is added only when a coarse instruction overfits
- [ ] MLD (Mistakes, Learnings, Desires) is collected as telemetry
- [ ] Self-reports are corroborated before promotion
- [ ] Ablation is performed: remove context whose effect doesn't survive testing
- [ ] Feedback is closed on later runs (outcomes actually improve)

## How Zero Applies This

Zero preserves key lessons in `.hermes.md` and `.tasks-context.md`. These ARE
the feedback infrastructure: lessons from failures (e.g., "npm publish is part
of project completion") are durable context for future sessions. The MLD
equivalent is Zero's session memory — but corroboration is manual since Zero
wakes fresh each session. The key is reviewing and updating context files with
what was learned.
