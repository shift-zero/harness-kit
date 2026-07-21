# Operational Playbooks

Harness engineering is not just philosophy — it provides operational procedures
for improving agent outcomes. These playbooks turn the 12 theses into
repeatable processes.

## Available Playbooks

| Playbook | Command | What it does |
|----------|---------|--------------|
| **Repository Review** | `harness-kit review` | Broad diagnostic: assess whether a repo's context, tools, architecture, proof, and authority let an agent complete real jobs |
| **Improve One Job** | `harness-kit improve` | Targeted intervention: baseline a specific job, find the gap, implement the smallest fix, re-verify |

## How they relate

```
Repository Review ──finds gaps──▶ Improve One Job ──closes loop──▶ Verified improvement
       │                                                                    │
       └──── Recurring: check the same journey after N changes ─────────────┘
```

## Authoritative Source

These playbooks are distilled from the [Harness Engineering anthology] by Ryan
Lopopolo. The full operational versions live in the original repository's
`playbooks/` directory.

[Harness Engineering anthology]: https://github.com/lopopolo/harness-engineering
