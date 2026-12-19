---
name: cb-make-prototype
description: Build and serve a throwaway visual prototype to review app screens or compare feasible design options in the browser. Use when the user asks to make a prototype, mock up screens, or try different layouts or interactions before implementation.
license: MIT
compatibility: Portable Agent Skills format for VS Code/Copilot, OpenCode, and other clients that support SKILL.md. Requires file write access and a way to run a local preview server; use a browser or screenshot tool when available.
metadata:
  workflow: understand-build-review-loop
  domain: prototyping
---

# Make a Prototype

Iterate toward a clickable prototype of the screens or options under review until one of these terminal conditions is reached:

- The user confirms the prototype reflects what they imagined and considers it finished.
- The user explicitly cancels or changes the task.
- The current harness enforces a hard tool, time, context, or step limit; when that happens, report the exact loop state and the next action needed so the prototype can be continued in a later session.

## Loop Contract

The loop always has exactly three phases, in this order:

1. Understand the Screens
2. Build
3. Review and Iterate

Enter each phase only after the previous one is complete. When the user requests changes, refine the existing prototype; do not restart it. A prototype is meant to outlive a single session: it lives in its own folder and can be picked up again later.

Maintain a concise loop state in the conversation or available memory:

- Scope: the screens or options under review and any flow needed to compare them.
- Fidelity and style: wireframe or high fidelity, and the visual reference agreed with the user.
- Location and Git: the demo folder and the exact temporary ignore rule and comment added for it, if any.
- Preview: the working URL and how to identify the server started for this demo.
- Language: the language of the prototype's text.
- Current phase: Understand the Screens, Build, or Review and Iterate.

## Phase 1: Understand the Screens

1. Use `prototype/` at the project root unless the user specifies another location. With no project, use `prototype/` in the working directory. Resume an existing demo for the same task; if the directory contains unrelated work, isolate this demo in a subfolder.
2. Identify the decision or screens under review, the target devices, and the states that affect the decision. Include just enough navigation and surrounding UI to judge the result. Recreate a whole view or project only if the user asks for that scope.
3. Inspect the project's stack, component and styling conventions, and data and interaction constraints. Use them to pick feasible options and an appropriate fidelity: a wireframe for structure or a closer visual match for appearance. Use the user's visual reference when supplied; otherwise use the project's styles or a neutral style if there are none.
4. Use English for the prototype's text by default and offer the user to change the language.

A pass is complete only when you can state the scope, the relevant constraints, the fidelity, the location, and the text language.

## Phase 2: Build

Before writing any demo files, protect the location from Git:

1. Inspect the existing `.gitignore` that governs the demo location. If it already ignores the directory, preserve its rules as-is. Otherwise, if the file exists, append a directory rule anchored to that file's location (for example, `/prototype/` in the project's `.gitignore`) with an adjacent comment marking it as temporary. Leave a missing `.gitignore` alone.
2. Check for tracked paths under the demo location and keep demo files separate from tracked work. Use [`git check-ignore`](https://git-scm.com/docs/git-check-ignore) to verify planned demo paths wherever an ignore rule is in place; recheck the actual files before handoff. Keep the demo and the temporary rule out of commits.
3. Record the exact rule and comment added for this task, if any. When resuming, use this record to identify your own rule and avoid adding it twice.

Follow [the stack reference](references/prototype-stack.md) and [the screen patterns](references/screen-patterns.md) to build the demo:

1. Keep all demo files inside the demo folder. Use static HTML/CSS/JS with no build step or installation. Reuse styles or assets where practical and approximate project components only to the fidelity required by the decision.
2. Use plausible sample data that matches the real project's data shape, volume, and relevant states. Each option should be implementable within the constraints found in Phase 1. Call out approximations that could affect the choice.
3. Wire up only the navigation and interactions under review. When comparing options, give each a descriptive name and a control or link on the entry page that opens it. Use the same starting data for a fair comparison.
4. Give important regions and controls stable, descriptive IDs. Include the numbered-badge debug script and a short prototype `README.md` so the demo can be resumed later.

Build is complete only when the agreed scope is interactive and each option can be opened from the entry page.

## Phase 3: Review and Iterate

1. Always start a preview server yourself using [the serving instructions](references/prototype-stack.md#serving-and-viewing), even for a single HTML file. Before sharing, [verify the rendered preview](references/prototype-stack.md#checking-the-rendered-preview) at the entry URL and each option URL. Fix loading or rendering failures, then recheck. Leave the server running for the user.
2. Share the verified preview as a clickable link and a copyable full URL using the [short handoff format](references/prototype-stack.md#sharing-the-preview). When there are alternatives, include their labels and direct links in the same format. Ask which option the user prefers or what to revise. Use screenshots when helpful.
3. List the key elements by number, up to about twenty, and mention the `?debug=1` flag or corner button. When changes are requested, update the existing demo and share the working link again. Call out any changes to element numbers.
4. On confirmation, record the accepted design or chosen option and where the demo lives. Keep the demo and its ignore protection until the selected design has been implemented and verified.

## Cleanup after implementation

This loop ends at design review. When a separate implementation task puts the selected design in the real application and verifies it through the normal entry point, stop the demo server. Ask whether the demo can be deleted. Once the user agrees, remove the demo files and directories created for this task, preserving unrelated work. Remove `prototype/` itself only if it is empty and was created for this demo.

After the demo files are gone, remove only the temporary `.gitignore` rule and comment recorded for this task. Preserve every pre-existing rule, all unrelated changes, and any rule whose ownership is unclear. If the demo is kept or implementation is still pending, leave its ignore protection in place.

## Reliability Rules

- The prototype is throwaway by design: no production-quality code, no premature abstraction, no features beyond what the screens need.
- The only project file outside the demo that this skill may edit is the existing `.gitignore`. Keep application code and configuration out of the demo workflow.
