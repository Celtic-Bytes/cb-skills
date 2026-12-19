---
name: cb-goal-loop
description: Implement and verify a concrete coding task in a plan–implement–verify loop. Use when the user asks to build, fix, refactor, or test code and deliver a validated result.
license: MIT
metadata:
  workflow: plan-implement-check-loop
  domain: programming
---

# Goal Loop

Plan, implement, and verify. Use evidence to correct your own work rather than asking the user to validate what you can check yourself. Keep the plan proportional to the task.

## Plan

1. Translate the request into observable acceptance criteria. Ask only when missing information blocks progress or guessing would materially change the outcome.
2. Inspect the affected path, its callers, and nearby tests. Look for code and checks you can extend before adding new ones. Prefer the project's recommended code index or navigation tool when available; fall back to targeted searches and reads. Consult official documentation for the project's version when an external detail matters.
3. Choose the smallest coherent change and the smallest reliable check for each acceptance criterion.

## Implement

- Reuse suitable code and tests. Match local conventions and avoid unrelated changes or speculative abstractions.
- For a bug, when practical, run a regression check before the fix and confirm it fails for the reported reason. After the fix, rerun the same check.

## Verify and iterate

- Verify the behavior, not just the test result. A passing check counts only if it would detect the relevant failure. Assert an observable outcome, not just a call or success message. Exercise the real path through the point where the failure could occur; mock only dependencies outside that path. If a focused test bypasses the affected integration, run a targeted smoke check through the actual entry point.
- Start with focused checks, then run broader checks in proportion to risk. If no automated check is available, use the smallest observable manual or artifact check that covers the criterion. Report checks you could not run and behavior they leave unverified.
- When a check fails, use the result to revise the smallest affected change or assumption, then verify again. Revisit the plan only if the evidence invalidates it. Change a failing test only if you can show it asserts the wrong behavior or has a faulty setup; preserve its ability to catch the regression.
- Finish when the acceptance criteria are verified. Summarize what changed and the checks that support it; do not require user confirmation. If progress depends on missing access, evidence, or a user decision, or there is no new check or hypothesis to pursue, report the blocker, what remains unverified, and the next useful action.
