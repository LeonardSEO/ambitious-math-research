# Sources and original design

This plugin is an original workflow written for Leonard van Hemert. It combines precise proof search, enthusiastic communication, direct reuse of established lemmas, proportionate scrutiny, and separate contribution assessment. No upstream source code or complete skill text is bundled.

## Influences

- [OpenAI's published Cycle Double Cover task prompt](https://cdn.openai.com/pdf/04d1d1e4-bc75-476a-97cf-49055cd98d31/cdc_prompt.pdf): exact definitions, diverse approach families, early independence, critical candidate checking, and persistence. Its task-specific agent count and effort floor are not defaults in this plugin. The PDF is a primary prompt source, not a claim that this workflow has reproduced the result.
- [long-horizon-prompting](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/main/skills/long-horizon-prompting/SKILL.md): outcome-driven briefs, exact completion conditions, and maintaining diversity. Its repository uses the [MIT license](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/main/LICENSE), copyright 2025 Context Engineering Agent Skills Contributors. No empirical claim made by that skill is adopted as an established result here.
- [prove-that-shit](https://github.com/meleantonio/prove-that-shit): attempt, diagnose, replace, draft, challenge, and repair as a reusable research loop. Its repository uses the [MIT license](https://github.com/meleantonio/prove-that-shit/blob/main/LICENSE), copyright 2026 meleantonio. Its fixed pipeline, problem-rejection rules, and unlimited return conditions are not imported.
- Leonard's Riemann research and publication audit: preserve proved results; distinguish detection from exclusion and fixed-parameter control from a global estimate; separate proof, priority, and acceptance; keep a focused publication distinct from a complete research archive.

The external repositories' MIT notices must accompany any future substantial copying from them. These references acknowledge conceptual influences; they do not assert an upstream affiliation, endorsement, or guaranteed research performance. OpenAI's PDF is linked rather than redistributed.

## Lean extension

The optional Lean workflow uses original instructions informed by the [official Lean proof-validation guide](https://lean-lang.org/doc/reference/latest/ValidatingProofs/). [lean-lsp-mcp](https://github.com/oOo0oOo/lean-lsp-mcp) is linked as optional tooling; no server code is bundled. Lean, mathlib, and their documentation remain separate upstream projects.

## Verification boundary

Skill validation checks packaging and metadata. Behavioral exercises test decisions on the supplied scenarios. Neither establishes that an arbitrary future argument is correct, that an original discovery will occur, or that all open problems are solvable within a given budget.
