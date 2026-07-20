# Thesis 5: Make Capabilities Legible and Operable

## Summary

A capability becomes usable when the worker can discover it at the moment of
need, recognize when it applies, invoke it correctly, interpret bounded results,
recover from failure, and verify its effect in the real system.

## Core Argument

**The complete loop:** Discover → Select → Invoke → Interpret → Repair → Verify.
Every edge in that loop contributes context to the trajectory. A broken edge
means the capability might as well not exist.

**Design every result as context.** The worker decides what happened from success
output, errors, logs, and repair hints. Useful behaviors: quiet success, bounded
stable structure, violated invariant on failure, known recovery action,
retrieval path for omitted detail, dry-run mode for consequential effects.

**Failure-only tool output.** Suppress passing noise, expose the failing portion.
The suppression belongs at the tool boundary — the tool runs the complete job,
preserves full output and true exit status, returns the bounded result needed
for the next decision.

**Expose the smallest interface that closes the job.** Native commands work well
for capabilities already in the model's experience. Domain tools earn their place
when they make inaccessible systems addressable or compress repeated operational
mechanics into the concepts the job uses.

**Descend to a missing primitive.** When the work reaches an unavailable
primitive, treat it as a nested whole job. Build or import the smallest durable
capability, then return to the original outcome.

## Key Sources

- [Make Capabilities Legible and Operable (full thesis)](https://github.com/lopopolo/harness-engineering/tree/trunk/docs/tool-legibility/)
- [Tool-discovery contract](https://hyperbo.la/w/tool-discovery/)
- [CLI and MCP comparison](https://x.com/_lopopolo/status/2031821445454876896)
- [Agent Utilization Is the New Performance Ceiling](https://hyperbo.la/w/agents-agents-agents/)

## Actionable Checklist

- [ ] Every capability available to the worker has a discoverable entry point
- [ ] Tool output is designed as context: quiet success, actionable errors
- [ ] The smallest interface that closes the job is preferred
- [ ] Failure-only output suppresses passing noise
- [ ] The worker can descend to missing primitives (build what it needs)
- [ ] Dry-run and inspection modes exist for consequential operations
- [ ] Postcondition queries let the worker verify results

## How Zero Applies This

Zero's tools (terminal, read_file, write_file, patch, browser, etc.) are
discoverable via their schemas. The CLI tool harness-kit should follow the same
principle: `harness-kit` lists capabilities, `harness-kit thesis N` deep-dives,
`harness-kit scaffold` applies. Every command should have quiet success and
actionable errors.
