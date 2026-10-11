# Lean assurance and optional tooling

Read this reference for formal completion, dependency interpretation, or a tooling limitation. Analytical proof development does not require loading it.

## Evidence appropriate to the claim

| Evidence | What it supports | What remains to check |
|---|---|---|
| Written analytical proof | Mathematical use within its proved hypotheses | Any specific substantive objection |
| Source translation | A candidate formal statement and argument | Elaboration, proof completion, and statement correspondence |
| Relevant successful build | Acceptance of the declarations in that environment | Warnings, transitive axioms, and intended meaning |
| Build plus statement comparison and axiom inspection | Formal verification of the named target under the disclosed trust boundary | Any specifically justified additional checking |
| Replay or independent external checking | Additional assurance against specified checker or metaprogramming risks | Intended meaning and the remaining trust assumptions |

Use the project's documented commands. Typical targeted commands in an existing Lake project are `lake env lean path/to/Proof.lean` or `lake build +ModuleName`; the module name and path must be real project targets. Preserve `lean-toolchain` and `lake-manifest.json` rather than updating the project to match remembered APIs.

Write `#print axioms FullyQualified.target` in the checked environment and retain its output. It reports the target's transitive axioms. The usual built-in logical axioms are `propext`, `Classical.choice`, and `Quot.sound`. `sorry` and `admit` can yield a successful compilation but introduce `sorryAx`; imported incomplete results can introduce it indirectly. A custom axiom encoding the conjecture is an assumption, not its solution.

Native evaluation may introduce `_native` or compiler-trust dependencies depending on the Lean version. Inspect the actual output and version-specific documentation rather than declaring these kernel-only checks or rejecting every computational proof. Make the trust extension explicit.

For a concrete concern about unchecked declarations or unreviewed metaprogramming, consider `lean4checker --fresh` if supported and available. For a high-risk adversarial submission, a separately specified trusted challenge and `comparator` with external checking may be appropriate. These are escalation options, not mandatory steps for every lemma. Neither is installed by this plugin.

## Lean-LSP-MCP

An already available [lean-lsp-mcp](https://github.com/oOo0oOo/lean-lsp-mcp) connection can expose diagnostics, goals, and searches. Discover its live tool names and schemas; do not hard-code them or pretend a connection exists. CLI fallback is sufficient for this plugin. Installing or configuring a server, runtime, or library is a separate authorized task.

## Primary references

- [Lean: validating proofs](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)
- [Lean: axioms](https://lean-lang.org/doc/reference/latest/Axioms/)
- [Lean: Lake](https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/)
- [mathlib documentation](https://leanprover-community.github.io/mathlib4_docs/): use documentation matching the project's dependency revision where possible.

These links provide maintained background. The recorded project versions and actual command outputs determine what was checked.
