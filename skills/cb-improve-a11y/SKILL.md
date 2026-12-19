---
name: cb-improve-a11y
description: Analyze and improve the accessibility of a web site by URL, a single component, or an entire project. Baseline audit with Lighthouse or axe-core, a plan grounded in WCAG 2.2, and implementation with a risk gate. Use when the user asks to improve accessibility, fix a11y or WCAG issues, audit screen reader or keyboard support, fix contrast or ARIA problems, or make a site usable for everyone.
license: MIT
compatibility: Portable Agent Skills format for VS Code/Copilot, OpenCode, and other clients that support SKILL.md. Requires repository or URL access; browser, Lighthouse, axe-core, or network tools are used when available.
metadata:
  workflow: investigate-implement-verify-loop
  domain: accessibility
---

# Improve Accessibility

Iterate toward the user's accessibility goal until one of these terminal conditions is reached:

- The post-change verification confirms the planned improvements and the user confirms the task is complete.
- No measurable improvement target applies (a static project with no URL, no component, and no audit tooling), and the user confirms the task is complete.
- The user explicitly cancels or changes the task.
- The current harness enforces a hard tool, time, context, or step limit; when that happens, report the exact loop state and the next action needed.

## Loop Contract

The loop always has exactly three phases, in this order:

1. Investigate and Plan
2. Implementation
3. Verification

Enter each phase only after the previous one is complete. When verification does not show the expected improvement or the user says the goal is not complete, return to Investigate and Plan and refine the existing plan with what was learned; keep the same plan across passes rather than restarting it.

Maintain a concise loop state in the conversation or available memory:

- Goal: the user's success condition in concrete terms (a WCAG level to meet, a score target, a specific rule or audit to fix).
- Baseline: the pre-change audit results that measure the starting point, including the violations by rule.
- Plan: the current ordered plan, each item tagged with its risk category.
- Evidence: audit results, documentation findings, repository findings, and user answers.
- Current phase: Investigate and Plan, Implementation, or Verification.

The default conformance target is WCAG 2.2 level AA; use level A when the user names a lower target and level AAA only when the user asks for it explicitly.

## Tool Detection

At the start of the first pass, inspect the tools available in the current harness and record what the baseline and post-change audits can use. Use any accessibility MCP server or terminal program that serves an audit. When no audit tool is visible, state that briefly and continue with static analysis of the code.

Typical capabilities, in order of preference:

- In-browser audit via an installed accessibility MCP (for example a `lighthouse_audit` tool).
- axe-core CLI: `npx @axe-core/cli <url> --tags wcag2aa` — the deepest automated rule coverage, and it can scope to a single component with a CSS selector.
- Lighthouse CLI: `npx lighthouse <url> --output json --only-categories=accessibility` (Node 22+).
- Static analysis: reading the project's HTML templates, components, ARIA usage, forms, tables, images, and stylesheets.

The available scope depends on the target:

- A public URL or a local project with a dev server: full automated audits are possible; axe-core can also scope to one component with `--include`.
- A single component inside a running app: axe-core with `--include "<selector>"` audits that component in context.
- A project without a runnable server: static analysis only, and the project's own test suite can run axe-core in the DOM (`axe.run()`); state that and plan accordingly.

Use the same tool, the same rules or tags, and the same scope for the baseline and the post-change audit so the comparison is meaningful. Capture the full JSON output of the baseline; the violations list with rule IDs is what the post-change run is compared against.

## Phase 1: Investigate and Plan

1. Detect the target: a web site by URL, a single component, or an entire project. When it is ambiguous, ask one clarifying question.
2. Run the baseline audit with the best available tool from Tool Detection and record the results as the Baseline: the accessibility score (for Lighthouse), the violations grouped by rule ID (for axe-core), and the incomplete results that need manual review.
3. Read the project: HTML structure and landmarks, heading hierarchy, images and text alternatives, forms and labels, tables, ARIA usage, color and contrast in stylesheets, focus management, `lang` attributes, and the viewport meta tag.
4. Walk the manual checklist from `references/a11y-tools.md` (keyboard flow, focus behavior, screen reader experience) for what automation cannot see, and note what the user can verify later.
5. Consult the supporting references for the branches the baseline and the code point to:
   - `references/wcag-22.md` for the WCAG 2.2 levels and the success criteria that apply to the violations found.
   - `references/common-issues.md` for the concrete fixes of each issue category.
   - `references/a11y-tools.md` for exact commands to run the baseline and post-change audits and the manual checklist.
6. Build the ordered plan. Each item states the change, the WCAG success criterion or audit it addresses, and its risk category (Safe or Risky, defined in the Risk Gate). Order safe items first so visible progress accumulates before any risky decision is needed.

A planning pass is complete only when you can state:

- The baseline numbers or the closest available measurement.
- The list of concrete improvements, each tagged Safe or Risky.
- The verification method that will be used in Phase 3 (the same audit tool, rules, and scope as the baseline).

## Risk Gate

Classify every plan item before implementation:

- **Safe — apply without asking:** image `alt` attributes, `aria-label` and `aria-labelledby` on existing elements, form labels and error associations, color contrast fixes, heading hierarchy, `lang` on the document, table `caption` and `scope`, visible focus styles, skip links, touch target sizes, and the viewport meta tag.
- **Risky — explain and confirm first:** refactoring to semantic HTML that changes the DOM structure; replacing custom components with ARIA widgets (menus, dialogs, tabs, accordions); changing global focus management; migrating a UI component library; reordering the DOM to match the visual reading order.

For each risky item, tell the user what changes, why it is risky (what can break: layout, existing ARIA contracts, screen reader behavior, dependent styles, third-party components), and ask whether to proceed. When the user declines an item, keep it in the plan as skipped and continue with the rest.

## Phase 2: Implementation

1. Apply the Safe items first, keeping changes minimal and consistent with the project's style.
2. Apply the Risky items only after the user confirms each one (or a confirmed group of them).
3. Use native semantic HTML elements before ARIA: a `<button>` over a `role="button"` div, a `<dialog>` over a custom modal, a real `<nav>` over a `role="navigation"`. Add ARIA only where no native element fits the pattern.
4. Keep implementation KISS, YAGNI, and DRY: the simplest correct change, no speculative features, one home for each piece of shared knowledge.
5. When the project has a test or validation system, use it to confirm that the changes do not break existing behavior; when practical, add `axe.run()` to the tests that render the affected component.

Implementation is complete only when every confirmed plan item has been applied and the post-change audit is ready to run.

## Phase 3: Verification

1. Run the post-change audit with the same tool, the same rules or tags, and the same scope as the baseline.
2. Compare the results item by item: the accessibility score, and the violations by rule ID — which rules failed before, which pass now, and whether new violations appeared.
3. Re-walk the manual checklist for the items the audit cannot see (keyboard flow, focus direction, screen reader announcements) and note which ones the user should verify.
4. When the comparison shows the planned improvements, summarize the evidence — baseline versus post-change — and ask the user whether they consider the task complete.
5. When the comparison does not show the expected improvement, preserve the post-change results as evidence: analyze which rules did not move and why, and return to Phase 1 on the same goal.
6. When the user confirms completion, stop the loop and provide a concise final summary with the baseline, the post-change numbers, the items applied or skipped, and the manual checks the user should perform.

Ask completion directly, for example: "Do you consider this accessibility improvement complete, or should I continue iterating?"

## Reliability Rules

- Treat automated results as a floor, not a ceiling: axe-core finds on average about 57% of WCAG issues automatically and returns zero false positives; whatever it marks incomplete needs manual review, and state that limit in every summary.
- Keep the scope on the pages and components the evidence points to; widen it only when that evidence shows the problem is elsewhere.
- Ground every recommendation in the supporting references; when a rule is not covered there, consult the official WCAG 2.2 documentation (w3.org) before applying it.
- When a command cannot be run, say why and use the next best verification method.

## Portable Harness Notes

Map each phase to the tools the current harness exposes (file, search, terminal, browser, MCP). The required behavior is the loop, not a specific tool name.
