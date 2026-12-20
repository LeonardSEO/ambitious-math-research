![Ambitious Math Research — Explore boldly. Prove precisely. Build on progress.](assets/banner.svg)

# Ambitious Math Research

**Eight focused agent skills for ambitious mathematical research, diverse proof search, constructive scrutiny, and optional Lean formalization.**

[![Validate plugin](https://github.com/LeonardSEO/ambitious-math-research/actions/workflows/validate.yml/badge.svg)](https://github.com/LeonardSEO/ambitious-math-research/actions/workflows/validate.yml)
[![Latest release](https://img.shields.io/github/v/release/LeonardSEO/ambitious-math-research)](https://github.com/LeonardSEO/ambitious-math-research/releases/latest)
[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-blue.svg)](LICENSE)
[![Skills: 8](https://img.shields.io/badge/skills-8-38bdf8)](skills)
[![Lean: optional](https://img.shields.io/badge/Lean-optional-fbbf24)](references/lean-assurance.md)

Give your agent a precise problem and room to make progress. This plugin helps it develop genuinely different approaches, pursue the decisive proof step, use established lemmas immediately, and explain achievements with confidence and enthusiasm. Focused audits turn objections into concrete repairs. Optional Lean skills distinguish the intended theorem from the declaration a checker actually accepts.

Created by **Leonard van Hemert**. An original workflow informed by the published Cycle Double Cover research prompt and practical mathematical research; see [sources and attribution](references/sources.md). No particular model, fixed agent count, or mandatory computer proof is required.

[Install](#install) · [Examples](#start-with-a-real-problem) · [Skills](#choose-a-focused-skill) · [Lean](#optional-lean-support) · [Releases](#updates-and-releases) · [Validation](#what-has-been-checked)

## Install

Use a Codex CLI with plugin marketplace support:

```bash
codex plugin marketplace add LeonardSEO/ambitious-math-research --ref main
codex plugin add ambitious-math-research@leonardseo-math
```

Start a **new Codex session**, then invoke the appropriate skill by name or select it in the skill picker. Installation registers the plugin in your Codex environment; it does not edit your research papers or install Lean.

For a reproducible snapshot, use `--ref v0.2.0` instead of `--ref main` when registering a fresh marketplace. The [release archive](https://github.com/LeonardSEO/ambitious-math-research/releases/latest) also provides a standalone Agent Plugins 1.0 package with a Codex compatibility manifest. Other hosts need their own supported plugin-import flow.

## Start with a real problem

**Create an ambitious brief without starting research**

```text
$research-brief Turn this conjecture and the supplied papers into an exact research
brief, a motivating launch prompt, and a one-paragraph goal draft.
Include the quantifiers, edge cases, and what would count as a complete resolution.
Do not activate the goal or start research yet.
```

**Continue from proved results**

```text
$research-orchestration Resume from CHECKPOINT.md and use the established lemmas.
Develop genuinely different mechanisms for the remaining uniform estimate.
Pursue the strongest concrete next step and challenge its decisive inference.
Explain what each achievement enables, with enthusiasm grounded in the mathematics.
```

**Challenge a candidate proof**

```text
$proof-audit Reconstruct the decisive step in this argument.
Check its actual hypotheses, parameter dependencies, and interchange of limits.
Return a concrete objection and repair obligation if it fails; state plainly
what is proved if it succeeds. Do not edit the manuscript.
```

**Strengthen momentum**

```text
$research-momentum Write a short reinforcement prompt for the current agent.
Encourage confidence, persistence, and enthusiasm about the actual progress.
Keep the main theorem and its remaining proof obligation exact.
```

**Pause with a useful handoff**

```text
$research-closeout Finish only the current bounded work, integrate complete results,
and preserve the exact next step. Assess whether this manuscript is ready to share,
would benefit from waiting, or needs substantive repair. Publish nothing.
```

## Choose a focused skill

| Your task | Skill | Result |
|---|---|---|
| Define the problem and launch instructions | [research-brief](skills/research-brief/SKILL.md) | Exact target, motivating prompt, concise goal draft |
| Execute or resume mathematical work | [research-orchestration](skills/research-orchestration/SKILL.md) | Diverse approaches, dynamic delegation, concrete proof steps |
| Maintain confidence and communicate progress | [research-momentum](skills/research-momentum/SKILL.md) | Enthusiastic, specific updates and reinforcement |
| Inspect a supplied mathematical argument | [proof-audit](skills/proof-audit/SKILL.md) | Decisive findings, scoped verdict, repair obligations |
| Assess originality and significance | [contribution-review](skills/contribution-review/SKILL.md) | Comparison with primary literature and precise contribution claims |
| Wind down or prepare a manuscript | [research-closeout](skills/research-closeout/SKILL.md) | Bounded completion, checkpoint, publication recommendation |
| Translate a theorem into Lean | [lean-formalization](skills/lean-formalization/SKILL.md) | Statement mapping and a focused formal argument |
| Assess formal proof evidence | [lean-verification](skills/lean-verification/SKILL.md) | Actual target, diagnostics, transitive axioms, and verdict |

Skills are collaborators, rather than eight mandatory stages. The [routing map](references/workflow-map.md) explains when a handoff helps. Subagents use the host's native tools, available capacity, and current model defaults. If delegation is unavailable, the agent works sequentially and states that limit.

## Research principles

- **Expect useful progress.** Difficulty or a problem's open status is not a standalone reason to stop. Seek concrete mechanisms and proof obligations.
- **Use proved results immediately.** External acceptance and novelty assessment are separate from a complete mathematical argument.
- **Keep approaches genuinely different.** Preserve early independence and group routes by mathematical mechanism. An equivalent unproved conjecture remains a gap.
- **Celebrate concrete achievements.** Enthusiasm, including an occasional “Eureka,” belongs with a real discovery and its implications. The exact theorem still determines the claim.
- **Check what matters.** Audit load-bearing inferences. Reopen settled checks for changed hypotheses, new applications, or specific objections.
- **Respect limits and pauses.** Preserve the original target, user budget, and authorization. Goal drafts do not activate goals; publication advice does not publish anything.

The [templates](templates) cover launch, reinforcement, restart, proof audit, closeout, and Lean handoffs. The [state examples](references/state-examples.md) show compact route, claim, and checkpoint records. These workflows organize research; they do not guarantee a solution to an open problem.

## Optional Lean support

Lean is useful for a requested formal proof or a decisive lemma where formal assurance adds value. It is optional for analytical research. A complete analytical proof can support subsequent work while its translation continues.

```text
$lean-formalization Formalize the supplied bridge lemma in this existing Lean project.
Preserve the theorem's hypotheses and reuse matching library results.
Use the pinned toolchain; expose any remaining formal obligations.
```

```text
$lean-verification Check whether Main.bridge proves the original stated theorem.
Compare its elaborated type and definitions, inspect build diagnostics, and record
its transitive axioms. Separate incomplete formalization from analytical proof status.
```

The skills use an available Lean/Lake project or an existing Lean-LSP-MCP connection. They do not install or upgrade Lean, mathlib, or a server automatically. A successful build with `sorryAx`, an assumed target, or a weaker statement does not establish the intended theorem. Standard logical axioms are not mistaken for missing mathematical lemmas. See [Lean assurance](references/lean-assurance.md) for evidence levels and optional stronger checks.

## Updates and releases

Each release matches the version in `plugin.json`. Release assets include a standalone plugin ZIP and `SHA256SUMS`; compare the downloaded ZIP with its checksum before importing it.

For a marketplace following `main`:

```bash
codex plugin marketplace upgrade leonardseo-math
codex plugin add ambitious-math-research@leonardseo-math
```

Start a new session after updating. A pinned marketplace stays on its selected ref until you change it. Releases are published deliberately; there is no background upstream synchronization. The public GitHub package and any separately saved private account plugin have independent release states.

See [CHANGELOG.md](CHANGELOG.md) for versioned changes.

## What has been checked

Package checks cover both manifests, eight skill declarations and UI metadata, the marketplace, local references, and release archive contents. Independent scenario exercises assess routing, immediate use of proved lemmas, concrete proof objections, contribution assessment, pauses, and Lean evidence interpretation. The [validation report](docs/validation.md) records the exercised scope and execution limits.

The repository itself contains research instructions, rather than a new mathematical theorem or a Lean proof corpus. Package validation and scenario exercises are not verification of future mathematical results. Lean compilation was not exercised for this release because a local toolchain was unavailable.

## Development and contributions

Use Python 3.11 or later in your preferred development environment:

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
python3 scripts/package.py --output-dir ../amr-release
```

GitHub Actions runs the package checks and tests on pushes and pull requests. The packager excludes repository administration, tests, development dependencies, and Git history; only the installable instructions, references, templates, assets, and public documentation enter the ZIP.

[Open an issue](https://github.com/LeonardSEO/ambitious-math-research/issues) with the plugin version, selected skill, expected behavior, and a small example that demonstrates the problem. Keep private manuscripts and credentials out of reports. Prefer a focused correction over adding a universal rule for one failed attempt.

## Credits and license

Original instructions and design by **Leonard van Hemert**, released under the [MITNC-1.0 license](LICENSE). Conceptual influences and optional upstream tools are credited in [sources](references/sources.md). No complete external skills or server implementations are bundled. This is an independent project, without an OpenAI or Lean endorsement.
