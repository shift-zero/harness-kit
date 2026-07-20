# Thesis 2: Deploy Into the Private Process-Data Iceberg

## Summary

General model weights contain only the visible tip of an organization's knowledge
iceberg. The work depends on a much larger submerged body of private, changing
process data: current records, local ontology, quality bars, procedures,
exception history, and authority relationships. Harness engineering is the
last-mile work of making that private data available to a capable worker as
context and tools.

## Core Argument

**The model does not have your data.** Organizations cannot presume that private,
changing operational knowledge will be present in general model weights or that
agents will reliably intuit which parts matter to a particular job.

**Keep each kind of truth with its owner.** Current records belong in systems
that already own their permissions, history, and update path. Search and
connectors retrieve an authorized slice without creating a second stale copy.
The target repository owns the knowledge required to change and verify itself.

**Pair each goal with a context curator.** A context-curator sidecar maintains
organizational context selected for a continuing purpose. Publication requires
source-owner permission, compatibility with destination readers, and a distinct
identity. Snapshots are bounded; volatile records remain in live systems.

**Promote stable decisions to their owner.** Decisions that should outlive a
conversation belong in the layer whose future work they govern. If a security
decision lives in Slack, an agent working for a new engineer won't know about it.
Encode it as a repository guardrail.

**Expose context and capability together.** Two coupled surfaces: retrievable
context that explains the domain, and bounded tools that let the worker inspect
and act where the process lives.

**Domain experts need a paved lane.** Standardized language, package workflow,
compatible runtime, small approved toolkit. Let scientists, analysts, operators
turn an investigation into a reviewable artifact.

## Key Sources

- [Deploy Into the Private Process-Data Iceberg (full thesis)](https://github.com/lopopolo/harness-engineering/tree/trunk/docs/last-mile-deployment/)
- [What Does It Mean to Do a Good Job?](https://hyperbo.la/w/what-does-it-mean-to-do-a-good-job/)
- [How PMs Ship 100K Lines of Code](https://www.aakashg.com/how-pms-ship-100k-lines-of-code/)
- [Basis's context repositories in OpenAI Build Hour](https://rewiz.app/channels/%40openai/build-hour-api-codex)
- [Coding Agents for Technical Non-Engineers](https://hyperbo.la/w/coding-agents-for-technical-non-engineers/)

## Actionable Checklist

- [ ] Private process data is identified and documented
- [ ] Current records stay with their authoritative owners (not copied into repos)
- [ ] Each piece of organizational context has an owner for rights, retention, freshness, access
- [ ] Stable decisions are promoted from Slack/email/docs into the repository
- [ ] Context and capability are exposed together
- [ ] Domain experts have a paved lane for encoding their knowledge
- [ ] The deployment surfaces for real users are identified

## How Zero Applies This

Zero's context files ARE the private process-data projection for Jacob's projects.
They store what general weights don't know: project history, lessons learned,
credentials (safely), Jacob's preferences, and how to get things done. The files
are the "context curator" — a bounded projection of the knowledge needed for
each session. Credentials and volatile state stay in their authoritative sources.
