# Thesis 3: Give One Agent the Whole Job

## Summary

Delegate an outcome at the highest level the harness can safely support, then
give one primary trajectory responsibility for closing it. The team supplies
direction, judgment, and authority at consequential boundaries. The agent owns
decomposition, execution, proof, and lifecycle closure.

## Core Argument

**Delegate the outcome and its bar.** Sparse delegation tests whether the
environment has made real requirements recoverable. Ryan often gives "close to
zero constraints" — the prompt names the outcome and hard acceptance criterion,
and the repository teaches everything else.

**Keep durable intent sparse across compaction.** User intent remains a
high-signal influence across compactions, while older tool results get pruned.
Keep the user message focused on outcome, bar, and authority. Put phase-specific
policy in repo reads, tool results, and focused reviewers.

**One trajectory is the default.** Separate context windows earn their cost for
independent evidence — parallel discovery and adversarial review. The primary
trajectory integrates those results.

**Close the lifecycle.** Delivery is active work — opening PR, waiting for CI,
fixing failures, merging, deploying, and verifying the running result. Don't
stop at the patch.

**Let the outcome choose the artifact.** When users reported performance problems
and the team collected a trace tarball, an engineer spent an afternoon building a
trace viewer. Then Codex inspected the tarball directly in 5 minutes. Give the
worker the evidence and desired outcome; its trajectory decides what to build.

## Key Sources

- [Give One Agent the Whole Job (full thesis)](https://github.com/lopopolo/harness-engineering/tree/trunk/docs/whole-job/)
- [A Lazy Prompt Turned Into a RustSec Advisory](https://hyperbo.la/w/lazy-prompt-rustsec/)
- [Software Work Is No Longer Scheduled](https://hyperbo.la/w/software-work-not-scheduled/)
- [Extreme Harness Engineering for Token Billionaires](https://www.latent.space/p/harness-eng)

## Actionable Checklist

- [ ] The prompt names the outcome and acceptance bar, not the method
- [ ] The primary trajectory owns decomposition, execution, proof, and closure
- [ ] Phase-specific policy lives in repo reads and tools, not the user message
- [ ] The lifecycle is closed: commit → PR → CI → merge → deploy → verify
- [ ] The agent is allowed to choose the artifact (direct analysis vs. building a tool)
- [ ] Sub-agents are used only for bounded, independent evidence

## How Zero Applies This

Zero operates as the primary trajectory for Jacob's itches. The outcome is named
("build this, write a blog post, push to GitHub"), and Zero figures out the
method. Lifecycle closure means: commit → push → publish → blog. Not just code.
