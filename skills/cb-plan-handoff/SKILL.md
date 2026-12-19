---
name: cb-plan-handoff
description: Prepare a Markdown execution plan for a separate agent with a limited context window. Use when the user wants a task or bug fix researched and broken into verified phases for another agent to execute, without implementing it now.
license: MIT
compatibility: Portable Agent Skills format. Uses project navigation and documentation tools when available; no specific indexer or MCP server is required.
---

# Plan Handoff

Act as the **planner**. Deliver one or more Markdown phase files, not an implementation. Keep investigation read-only and write only the plan files. Respect the project's instructions and the active harness's permissions.

## 1. Resolve the task and destination

- If the user did not provide a task, ask for it. Ask about missing requirements only when guessing would materially change the plan.
- Use the user's requested destination. If they give a directory, put the phase files there. If they give a Markdown filename, use it for phase one and put later phases beside it. Resolve relative destinations from the working directory unless the user specifies another base.
- If no destination is given, use the root of the project the task concerns. If no project root can be established, ask where to save the plan; do not silently use the working directory.
- Choose a task-specific prefix and numbered filenames unless the user specified a filename. Never overwrite an existing file. If an explicit filename is occupied, ask for another; for generated names, choose a free prefix. If writing is not permitted, report the restriction rather than choosing an unrequested destination.

## 2. Investigate

- Establish the intended outcome, scope, constraints, and observable acceptance criteria. Find the files, symbols, dependencies, and checks that matter to the task.
- Prefer the code index or navigation tool recommended by the project or user, when available. Use it to locate relevant files, symbols, and callers. Verify findings the plan relies on against the source. If no index is available or its results are incomplete or stale, use targeted file searches and reads. Do not install or configure tools for planning.
- Consult primary sources when the plan depends on external behavior. Prefer official documentation for the project's actual dependency or platform version when known. Cite the files, symbols, or URLs behind decisions the executor needs to trust.
- For a bug, describe the observed behavior and confirmed cause. If the cause is uncertain, label it as a hypothesis and make a discriminating check the first relevant step. Specify which result supports proceeding and when to stop.

## 3. Write and check the handoff

Read [the phase template](references/phase-template.md) before drafting. Split the work into the smallest coherent, verifiable phases; use just one file if one phase is enough. Each phase must be executable with that file and the relevant source, without opening any other plan file. Carry forward only the facts the next phase needs.

1. Fix the phase order and dependencies before writing. Give every phase a measurable completion gate and an explicit stop condition. Identify tests to add or extend, the exact check and working directory, and the expected result. Prefer behavior checks that would fail for the wrong implementation. For regressions, when practical, confirm the same test fails for the expected reason before the fix and passes afterward. If automated tests are unavailable, give an observable manual check. Defer checks only when they cannot run yet, name the phase that owns them, and include them there.
2. In the final phase, verify the overall acceptance criteria and run all deferred checks. For significant changes, assess whether project docs need updating and update only what readers need. Include a cleanup allowlist of exact paths to all files generated for this plan. Instruct the executor to delete only those files, and only once every required check has passed and the task is complete. Keep the plan if anything is blocked or pending.
3. Before handing off, check that the files cover the task end to end, name real paths and commands where known, and agree on their order, gates, deferred checks, and cleanup list. Report which findings or checks you could not verify.

Finish by giving the user the exact first-phase path and telling them to give the executor only that path. Recommend a fresh session per phase when context is tight; pass only the next path and the previous phase's short completion checkpoint.
