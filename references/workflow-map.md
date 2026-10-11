# Skill routing and collaboration

Use the narrowest skill that answers the current request. Read a linked skill only when its distinct responsibility is needed. These are collaborators, not mandatory sequential stages.

| User intent | Entry skill | Optional handoff |
|---|---|---|
| Prepare a launch prompt or goal draft | research-brief | research-orchestration only when execution is requested |
| Execute or resume proof search | research-orchestration | proof-audit for a decisive candidate; research-momentum for a dedicated tone task |
| Write an enthusiastic update or reinforcement | research-momentum | no research execution implied |
| Inspect the supplied proof | proof-audit | contribution-review only for a separate novelty question |
| Assess what is new or significant | contribution-review | proof-audit if a correctness issue matters |
| Formalize a specified theorem in Lean | lean-formalization | lean-verification for a formal completion claim |
| Verify a supplied Lean proof | lean-verification | proof-audit for a substantive analytical gap |
| Wind down, pause, hand off, or prepare publication | research-closeout | bounded contribution-review or proof-audit when needed |

For a combined request, retain the user's order and constraints. A pause plus publication preparation remains a closeout task. A tone request remains a communication task. Skill instructions do not grant new permission to publish, activate goals, create user-owned chats, or message other tasks.

Subagents may return mathematical work to the existing orchestrator. Use the host's native task tools and actual limits. Do not configure or install a new model, server, or plugin to run this package.

Keep existing research artifacts when possible. Use [state examples](state-examples.md) when creating a first compact record. See [sources](sources.md) for influences and boundaries, not as a required reading list for every task.

Lean handoffs are optional unless the task requires formalization. Analytical proofs can be used directly while translation proceeds. See [Lean assurance](lean-assurance.md) only when formal evidence or tooling details matter. A supplied Lean verification task does not launch general research or novelty review.
