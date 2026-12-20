# Changelog

Version history of the agent pair (`coordinator` + `local-worker`). The two
agent files are one unit: they share the single version in [`VERSION`](VERSION)
and always move together. The Markdown agent format has no native version —
this file and `VERSION` are a repository convention for maintenance, not a
runtime requirement.

## 0.2.0

- Introduce a shared version for the pair (`agents/VERSION` +
  `agents/CHANGELOG.md`) with bump rules in `AGENTS.md`; the agent files
  still run without them.
- Coordinator resolves the worker model once per task and reuses it,
  revalidating only for concrete user, configuration, availability, or
  session reasons.
- User decisions (including exclusions), baseline behavior, and constraints
  become persistent, verifiable acceptance criteria — kept through
  corrections and compactions and updated with new decisions.
- Multi-phase launches add a concise overview (objective, requirements,
  baseline, acceptance criteria, dependencies) and pass its path to the
  worker at launch; single-phase briefs stay inline with the criteria
  included. The checkpoint records the acceptance criteria and, when
  reliably known, the worker model and shared agent version. No extra
  permanent logs.
- Every `COMPLETE`, including after a correction, triggers a mandatory
  independent review of the whole accumulated result against the current
  criteria (including updated user decisions), earlier corrections,
  regressions, side effects, and obsolete references — verifying real
  assertions. Relevant checks rerun on every delivery; the full suite runs
  on every delivery when inexpensive and before final acceptance whenever
  feasible even if costly. Omissions are explained, and a blocked mandatory
  gate is reported as a blocker, never accepted as passing.
- Correction cycles run without an arbitrary iteration cap; no premature
  success.
- Worker understands the whole plan before acting: later phases may be
  previewed for dependencies, but only the current phase executes,
  advancing only after verifying and checkpointing.
- Worker resumes from the overview, checkpoint, current phase, or latest
  applicable inline brief, reconfirming workspace, scope, and progress.
- Small, maintainable diffs and comments; nondeterminism (clock precision,
  timing boundaries, concurrency) is controlled rather than papered over
  with retries or longer timeouts.
- Reports are concise, proportional to the work, and state limitations.

## 0.1.0

- Retrospective untagged baseline: the initial version of the coordinated
  workflow (investigate, plan, delegate to one local worker, review; phased
  execution with checkpoints and `COMPLETE`/`BLOCKED` reporting). Recorded
  retroactively as the reference point for this changelog; no version was
  tagged or published for it.