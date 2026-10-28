---
name: goal-loop
description: Iteratively solve programming and code tasks with a strict planning, implementation, and verification loop. Use when the user asks to fix, build, refactor, debug, test, or complete code until a concrete goal is met.
license: MIT
compatibility: Portable Agent Skills format for VS Code/Copilot, OpenCode, and other clients that support SKILL.md. Requires repository access; internet and test execution are used when available.
metadata:
  workflow: plan-implement-check-loop
  domain: programming
---

# Goal Loop

Iterate toward the user's goal until one of these terminal conditions is reached:

- The relevant tests pass and the user confirms the task is complete.
- No testing framework exists, and the user confirms the task is complete.
- The user explicitly cancels or changes the task.
- The current harness enforces a hard tool, time, context, or step limit; when that happens, report the exact loop state and the next action needed.

## Loop Contract

The loop always has exactly three phases, in this order:

1. Planning
2. Implementation
3. Verification

Enter each phase only after the previous one is complete. When verification fails or the user says the goal is not complete, return to Planning and refine the existing plan with what was learned; keep the same plan across passes rather than restarting it.

Maintain a concise loop state in the conversation or available memory:

- Goal: the user's success condition in concrete terms.
- Plan: the current ordered plan, created once and refined on later passes.
- Evidence: relevant repository findings, documentation findings, test results, and user answers.
- Current phase: Planning, Implementation, or Verification.
- Next check: the smallest reliable check that can disconfirm the current hypothesis.

## MCP Use In Every Phase

At the start of each phase, inspect the tools available in the current harness and use any MCP server that serves that phase. When no useful MCP tool is visible, state that briefly and continue with native tools.

Examples of useful MCP capabilities:

- Planning: codebase search, architecture maps, dependency documentation, issue trackers, database schema discovery, API documentation, browser or web research.
- Implementation: code editing helpers, refactoring tools, generated code tools, language-aware navigation, dependency management, database migration helpers.
- Verification: test failure analyzers, browser automation, CI status, log search, API probes, database checks, telemetry, or environment inspection.

Rely only on tools that are actually available in the harness.

## Phase 1: Planning

1. Understand the goal. Convert the user's request into a concrete success condition.
2. Search the repository for affected or related code. Start from the user's named files, failing commands, errors, symbols, tests, or nearby implementation surfaces when available; identify what depends on the code to be changed (callers, dependent modules, shared utilities) so the plan covers the impact, not only the visible symptom.
3. Research the most recent available internet documentation for relevant APIs, frameworks, libraries, tools, or platform behavior. Prefer official documentation. When internet access is unavailable, say so and use local docs, lockfiles, package metadata, or installed source as the best available evidence.
4. Consider the reasonable alternative approaches before settling on one: when more than one path fits (a fix in place, a refactor, a configuration change), weigh them briefly — effort, risk, reversibility — and pick the simplest that meets the goal. When the choice materially changes the outcome or the user's intent is unclear, present the options with a one-line trade-off each and recommend one; do not brainstorm when there is a single obvious path.
5. Ask only the clarifying questions that block a correct solution: goal, constraints, expected behavior, or missing information.
6. Offer actionable recommendations that would improve the task outcome, such as a safer test scope, a simpler implementation, a better migration path, or a lower-risk rollout.
7. Create the plan on the first pass through Planning. On later passes, update the existing plan using new evidence from failed tests, user feedback, or implementation findings.

A Planning pass is complete only when you can state:

- The affected code path or the closest known place to investigate.
- The current hypothesis about how to achieve the goal or why the behavior fails.
- The smallest useful implementation step.
- The verification method that will be used in Phase 3.

## Phase 2: Implementation

1. Inspect the repository for a testing framework or existing validation system: manifests, scripts, CI files, test directories, and nearby tests.
2. When no testing or validation system exists, proceed directly to implementation and note that Phase 3 must ask the user for confirmation.
3. When a testing system exists, use TDD when practical:
   - Reuse or extend existing tests that already cover the desired behavior over duplicating coverage.
   - Add the smallest reliable failing test that proves the goal is not currently met.
   - Run the targeted test before implementation and confirm it fails for the expected reason.
   - Favor precise, behavior-scoped assertions over brittle or overly broad ones.
4. Implement the solution after the test design step is complete.
5. Keep the implementation KISS, YAGNI, and DRY: the simplest correct solution, no speculative features, one home for each piece of shared knowledge, and one clear reason to change per unit.

Implementation is complete only when the smallest coherent change for the current plan has been made and the verification command or user-confirmation path is ready.

## Phase 3: Verification

Use the most reliable check available for the goal.

1. Run the targeted checks first, then run the checks for the affected areas — and the full suite when it is quick to run — before asking for completion; compare against the baseline so a new failure in untouched code is visible as a regression, not noise.
2. When tests pass, summarize the evidence and ask the user whether they consider the task complete.
3. When tests fail, preserve the failing evidence as the most reliable signal of what is still wrong: analyze why they failed and return to Phase 1 with the new information.
4. When no tests exist in the repository, ask the user directly whether the task is complete.
5. When the user confirms completion, stop the loop and provide a concise final summary.
6. When the user says the task is not complete, treat their corrections as new evidence and return to Phase 1 on the same goal.

Ask completion directly, for example: "Do you consider this goal complete, or should I continue iterating?"

## Reliability Rules

- Prefer behavior-scoped tests over snapshot-only or implementation-detail tests.
- Keep the scope on the code path the current evidence points to; widen it only when that evidence shows the affected path is elsewhere.
- Treat failing assertions as evidence: fix the behavior, or replace a demonstrably invalid test with an explanation of why.
- Keep iterating through plan, implementation, and verification while the harness allows it.
- Keep changes minimal and consistent with the repository's style.
- When a command cannot be run, say why and use the next best verification method.

## Portable Harness Notes

Map each phase to the tools the current harness exposes (file, search, terminal, test, browser, MCP). The required behavior is the loop, not a specific tool name.
