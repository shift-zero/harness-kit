# Thesis 6: Make the Repository Teach the Agent

## Summary

Every file an agent reads influences what it predicts next. A coherent repository
teaches one local answer for each recurring concept: one authoritative owner, one
canonical pattern, and mechanically checked projections. The agent can infer what
good looks like from an example, reuse that inference elsewhere, and spend less
attention deciding which local idiom is current.

## Core Argument

**Code is part of the prompt.** What an agent reads becomes prompt material.
Uniform structure lets context learned in one file transfer across the codebase.
The model already contains many plausible ways to build software; the repository
prunes that latent space by selecting the team's intended choices.

**Nonfunctional requirements must be recoverable.** Quality attributes
(compatibility, maintainability, security, reliability, performance, polish) are
often unstated. They used to propagate through hiring, onboarding, and social
norms. In an agent-first world, they must be in the repository — as examples,
docs, types, tests, lints, architecture, and tools.

**Consistency compresses context.** One observability stack, command shape, and
package pattern lets the agent transfer context across the repository. Every
variation forces another round of discovery. "Make all the code the same."

**One concept, one authoritative owner.** Before creating a parser, manifest
type, version constant, or command, find the existing owner of the concept.
Extend that capability seam when necessary. Warning signs: a second parser for
something already modeled, exact versions copied into policy code, commands that
reimplement domain behavior.

**Finish migrations and install the ratchet.** A half-finished migration creates
competing prompts. Complete migrations remove contradictory precedent. A ratchet
(e.g., a lint rule) turns the new pattern into durable context.

## Key Sources

- [Make the Repository Teach the Agent (full thesis)](https://github.com/lopopolo/harness-engineering/tree/trunk/docs/domain-modeling/)
- [I Wrote 4,000 Lines of Code with ChatGPT in a Weekend](https://hyperbo.la/w/chatgpt-4000/)
- [Stop Treating Code as the Artifact](https://hyperbo.la/w/code-is-not-the-artifact/)
- [What Does It Mean to Do a Good Job?](https://hyperbo.la/w/what-does-it-mean-to-do-a-good-job/)
- [The Production Function Changed](https://hyperbo.la/w/production-function-changed/)

## Actionable Checklist

- [ ] Every concept in the repo has exactly one authoritative owner
- [ ] No second parser for a language already modeled
- [ ] No exact tool versions copied into policy code AND fixtures
- [ ] No JSON/YAML assembled from string fragments
- [ ] No commands that reimplement domain behavior
- [ ] All migrations to the current pattern are complete
- [ ] A ratchet (lint, test, check) prevents backsliding
- [ ] The repo has a single consistent pattern where variation is not deliberate
- [ ] Nonfunctional requirements are documented or encoded in the repo

## How Zero Applies This

Zero's context files (.hermes.md, SOUL.md, .tasks-context.md) are the
repository that teaches Zero how to work. They should:
- Have one authoritative owner for each concept
- Be consistent in structure and conventions
- Use progressive disclosure — short root, linked details
- Encode "what good looks like" in examples (like the Git commit message formats)
- Finish migrations (don't have old and new patterns side by side)
