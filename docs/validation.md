# Validation scope — v0.2.0

Release date: 11 October 2026. This document records package and behavioral checks, rather than mathematical discoveries.

## Package checks

The root manifest is checked against Agent Plugins 1.0. Offline repository checks cover the Codex compatibility manifest, eight skill declarations and UI metadata, the marketplace source, contained local Markdown links, the one-line goal template, and the banner SVG. Release packaging checks CRC and compares every archived file with its source. Regression fixtures check archive exclusions, symlink rejection, output location, manifest-version mismatch, and broken skill references.

The release preparation passed the official Agent Plugins 1.0 JSON schema, all eight skill-creator validators, 53 local reference checks, and all five regression tests. The 1440 × 480 banner was rendered and visually inspected.

## Independent workflow exercises

The initial six skills were exercised by three agents using limited context. The scenarios covered immediate use of a valid lemma, a refutable candidate prime formula, mechanism-level route diversity, correctness versus novelty, a pause with checkpoint, and a launch brief with a goal draft. A narrow routing ambiguity was repaired in version 0.1.0.

Two additional agents exercised the Lean extension by selecting from skill metadata and reading the relevant instructions:

- A compiled target depending on a custom axiom was classified as conditional, with a concrete replacement proof obligation.
- A target that assumes its own conclusion was recognized as a changed statement despite a successful build and empty axiom list.
- An unrelated unfinished declaration did not invalidate a target with a supplied complete dependency check.
- Missing tools led to an explicit execution limit, without installing dependencies or claiming a completed Lean run.
- An established analytical identity was used immediately to prove the requested inequality while separate Lean work remained stalled.
- Formalization preserved the specified theorem; a pause retained the exact Lean target, environment, and remaining goal without new work.
- Standard logical axioms were distinguished from unsupported mathematical assumptions.
- Reinforcement, Lean verification, and novelty review selected their respective narrow skills.

The agents found no defect in the extension. These exercises used supplied evidence and concrete analytical fixtures; they did not execute a Lean compiler, measure long-running research performance, or test automatic skill selection in a live installed host.

## Execution boundaries

No Lean/Lake/elan executable was available in the inspected local environment, so this release makes no Lean compilation claim. No runtime, mathlib, or MCP server was installed. The plugin contains instructions and templates, rather than a formally verified mathematical corpus.

GitHub CI checks the repository package and release-building path. A passing CI run does not verify a future mathematical proof. Local CLI installation syntax was inspected; ordinary host activation and live automatic routing were not tested.
