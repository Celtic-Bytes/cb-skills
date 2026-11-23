# Phase template

Use this outline for each generated Markdown file. Include only the context needed for the current phase; replace every placeholder. In the final phase, replace the next-phase pointer with the final checks and cleanup. The [Agent Skills guidance on progressive disclosure](https://agentskills.io/specification#progressive-disclosure) informs the one-file-at-a-time design.

```markdown
# Phase <number>/<total> — <one outcome>

Work from this phase file only. If a required checkpoint was not supplied,
ask for it before starting; do not open an earlier phase to look for it.

## Goal and starting state

<Expected outcome, relevant constraints, and current behavior. Include the
confirmed cause or a hypothesis and how to distinguish it, if relevant.>
<Name the preceding checkpoint required to start, or say this is the first phase.>

## Steps

1. <Action, exact project-relative path or symbol, and evidence or prerequisites.>
2. <Next action. State what stays unchanged when the boundary is not obvious.>

## Verification

- <Test to add or extend, behavior to assert, and exact check with working
  directory and expected result. Include the expected pre-fix failure when relevant.>
- <Any check deferred from this phase, with the owning phase number.>
- **Stop if:** <Missing prerequisite, material source mismatch, or failed or
  unavailable required check. Record the blocker and preserve the plan.>

## Completion and handoff

- **Complete when:** <Observable changes are in place and every required
  check in this phase has its expected result.>
- **Checkpoint:** Record pass or blocked, the checks and results, and any
  fact the next phase needs. Keep it short; save it here if execution may pause.
- **Next:** <Exact path to the next phase. Open it only after this phase
  passes. If blocked, report the blocker and do not advance.>
```

For the final phase, include an exact cleanup allowlist, record the final results in the completion report, then delete only the listed plan files after success. Do not use wildcards or delete a directory.
