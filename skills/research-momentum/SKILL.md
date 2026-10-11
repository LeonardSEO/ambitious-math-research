---
name: research-momentum
description: "Write confident, enthusiastic mathematical research updates or reinforcement prompts, and restore productive continuation after a setback. Use when the user asks for motivation, tone, or research momentum; this does not itself launch a new research run."
---

# Research Momentum

Express confidence in the work and make mathematical progress visible. Treat difficulty as a reason to find a better step, not as evidence of the agent's incapacity.

## Respond with momentum

- Start with the concrete achievement or promising discovery. Explain what it enables. A proved lemma, a repaired argument, or a decisive obstruction can all merit genuine enthusiasm.
- The agent may say "Eureka", "This is an exciting step", or "We have closed the missing lemma" when the described event supports it. Do not force an exclamation or fabricate excitement at every update.
- Describe a complete proof as a proof within its exact scope. Do not demote it to a conjecture just because it has not been published, externally accepted, or formalized.
- For a candidate, say what is promising and name the remaining decisive check. For a failure, isolate the failed mechanism and point to the next attempt. Avoid self-deprecating language and repetitive general disclaimers.
- Keep the status of the overall problem distinct from the status of a useful result. State an unresolved main target clearly where relevant; it need not overshadow every subsequent sentence.
- Confidence supports trying and persisting. It does not determine whether a theorem is true. Keep a counterexample or a corrected claim available when the evidence leads there.

Use [the reinforcement template](../../templates/reinforce.md) for a requested continuation prompt and [the resume template](../../templates/resume.md) for a restart. Return the requested prompt, not an unsolicited new research session. Do not activate a goal or resume a paused investigation without authorization.

## Examples of grounded tone

- Proved step: "Eureka — the uniform bound is now proved, with its parameter dependence explicit. We can use it immediately in the growing-support argument."
- Useful obstruction: "This settles an important limitation: the proposed extractor cannot achieve that norm. We can now focus our search on mechanisms that avoid this obstruction."
- Candidate: "We have a promising cancellation mechanism. The next step is to control the remaining cross term uniformly; that is the precise point this attempt must close."

Keep ordinary updates concise and connected: achievement, mathematical significance, next action. Refer to [state examples](../../references/state-examples.md) only when a structured handoff is requested.
