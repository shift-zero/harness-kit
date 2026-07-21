# ICM ↔ Harness Engineering Cross-Reference

**ICM** (Identity, Coherency, Modularity) and **Harness Engineering** are
complementary frameworks. ICM answers *what invariants to check*; Harness
Engineering answers *how to make those invariants stick*.

## The Mapping

| ICM Invariant | Harness Engineering Thesis | Integration |
|---------------|---------------------------|-------------|
| **Identity** — every artifact has one authoritative source | Thesis 6: *Make the repository teach the agent* — "One concept, one authoritative owner" | ICM's identity check finds duplicate owners; harness engineering provides the migration and ratchet to eliminate them |
| **Coherency** — no contradictions in the workspace | Thesis 6: *Consistency compresses context* + Thesis 9: *Turn feedback into infrastructure* | ICM finds incoherent states; harness engineering encodes the resolution as a durable control (test, lint, type, or architecture rule) |
| **Modularity** — bounded context, clear interfaces | Thesis 7: *Maximize autonomy inside explicit authority* + Thesis 5: *Make capabilities legible and operable* | ICM validates module boundaries; harness engineering makes those boundaries discoverable and testable by agents |

## The Feedback Loop

```
ICM Walk ──finds invariant violation──▶ Harness Engineering
       │                                       │
       │                                       ▼
       │                              [Turn Feedback Into Infrastructure]
       │                              - Type, API, test, lint, or runbook
       │                              - Encodes the repair as a durable control
       │                                       │
       │                                       ▼
       └────ICM Walk re-validates──────────[Verified invariant]
```

## Concrete Example: IC3 Violation → Durative Control

1. **ICM walk** finds that `API_KEY` is defined in 3 places (`.env`, `config.json`,
   and `constants.py`) — an IC3 (Identity) violation

2. **Harness Engineering** asks: *What is the earliest owning intervention?*

3. **Intervention**: Make `.env` the canonical source, parse tokens at the boundary
   (Thesis 6: "Parse uncertainty at the boundary"), add a structural test that
   catches any second definition

4. **Verification** (Thesis 8): The structural test fails if any new API key
   definition appears outside `.env`

5. **Fresh ICM walk** confirms IC3 no longer violated

## Why Together?

- **ICM without harness**: You know the invariant is broken but have no systematic
  way to make the repair durable
- **Harness engineering without ICM**: You have the tools to make things stick but
  no diagnostic framework for *which* invariants are broken
- **Together**: Diagnose → intervene → verify → ratchet → repeat

## Tools in This Ecosystem

- **`icm-walk`** (npm: `icm-walk`) — Validates a workspace against IC3 invariants
- **`harness-kit`** (this tool) — Reference, playbooks, and scaffolding for
  harness engineering
- **Combined**: Run `icm-walk` to find violations, then use
  `harness-kit improve` to close the loop
