---
name: cb-improve-seo
description: Analyze and improve the SEO of a web site by URL, a single component, or an entire project. Baseline audit with Lighthouse, a plan grounded in Google Search Central and Core Web Vitals, and implementation with a risk gate. Use when the user asks to improve SEO, audit a site, fix Core Web Vitals, optimize meta tags or structured data, or boost search rankings.
license: MIT
compatibility: Portable Agent Skills format for VS Code/Copilot, OpenCode, and other clients that support SKILL.md. Requires repository or URL access; browser, Lighthouse, or network tools are used when available.
metadata:
  workflow: investigate-implement-verify-loop
  domain: seo
---

# Improve SEO

Iterate toward the user's SEO goal until one of these terminal conditions is reached:

- The post-change verification confirms the planned improvements and the user confirms the task is complete.
- No measurable improvement target applies (a static project with no URL or audit tooling), and the user confirms the task is complete.
- The user explicitly cancels or changes the task.
- The current harness enforces a hard tool, time, context, or step limit; when that happens, report the exact loop state and the next action needed.

## Loop Contract

The loop always has exactly three phases, in this order:

1. Investigate and Plan
2. Implementation
3. Verification

Enter each phase only after the previous one is complete. When verification does not show the expected improvement or the user says the goal is not complete, return to Investigate and Plan and refine the existing plan with what was learned; keep the same plan across passes rather than restarting it.

Maintain a concise loop state in the conversation or available memory:

- Goal: the user's success condition in concrete terms (a score target, a specific audit to fix, a Core Web Vitals target).
- Baseline: the pre-change audit results that measure the starting point.
- Plan: the current ordered plan, each item tagged with its risk category.
- Evidence: audit results, documentation findings, repository findings, and user answers.
- Current phase: Investigate and Plan, Implementation, or Verification.

## Tool Detection

At the start of the first pass, inspect the tools available in the current harness and record what the baseline and post-change audits can use. Use any SEO MCP server or terminal program that serves an audit. When no audit tool is visible, state that briefly and continue with static analysis of the code.

Typical capabilities, in order of preference:

- In-browser audit via an installed SEO MCP (for example a `lighthouse_audit` tool).
- Lighthouse CLI: `npx lighthouse <url> --output json` (Node 22+).
- PageSpeed Insights API v5 over HTTP: combines lab (Lighthouse) and field (CrUX) data.
- Static analysis: reading the project's HTML templates, meta tags, structured data, images, routing, and configuration files.

The available scope depends on the target:

- A public URL: full lab and field audits are possible.
- A local project with a dev server: lab audits against the local URL are possible.
- A single component or a project without a runnable server: static analysis only; state that and plan accordingly.

Use the same tool and the same metrics for the baseline and the post-change audit so the comparison is meaningful.

## Phase 1: Investigate and Plan

1. Detect the target: a web site by URL, a single component, or an entire project. When it is ambiguous, ask one clarifying question.
2. Run the baseline audit with the best available tool from Tool Detection and record the results as the Baseline. For a public URL, capture the SEO score, the individual failed audits, and the Core Web Vitals where available.
3. Read the project: meta tags, heading structure, URLs and redirects, structured data, images, `hreflang`, `robots.txt`, and sitemaps.
4. Consult the supporting references for the branches the baseline and the code point to:
   - `references/google-search-central.md` for crawlability, indexability, meta tags, content structure, and image rules.
   - `references/core-web-vitals.md` for LCP, INP, and CLS targets and the most effective fixes.
   - `references/structured-data.md` for which schema types fit the site's content.
   - `references/lighthouse-tools.md` for exact commands to run the baseline and post-change audits.
5. Build the ordered plan. Each item states the change, the expected effect, and its risk category (Safe or Risky, defined in the Risk Gate). Order safe items first so visible progress accumulates before any risky decision is needed.

A planning pass is complete only when you can state:

- The baseline numbers or the closest available measurement.
- The list of concrete improvements, each tagged Safe or Risky.
- The verification method that will be used in Phase 3 (the same audit tool and the same metrics as the baseline).

## Risk Gate

Classify every plan item before implementation:

- **Safe — apply without asking:** meta tags (title, description, robots), image `alt` attributes, heading hierarchy, `hreflang` tags, `robots.txt`, sitemaps, adding new structured data, and image or asset optimization.
- **Risky — explain and confirm first:** changing URLs, canonical tags, or redirects; restructuring the route tree; changing the rendering architecture (SSR to SPA or similar); modifying existing semantic content; migrating or rewriting existing structured data.

For each risky item, tell the user what changes, why it is risky (what can break: rankings, inbound links, crawl paths, existing behavior), and ask whether to proceed. When the user declines an item, keep it in the plan as skipped and continue with the rest.

## Phase 2: Implementation

1. Apply the Safe items first, keeping changes minimal and consistent with the project's style.
2. Apply the Risky items only after the user confirms each one (or a confirmed group of them).
3. Keep implementation KISS, YAGNI, and DRY: the simplest correct change, no speculative features, one home for each piece of shared knowledge.
4. When the project has a test or validation system, use it to confirm that the changes do not break existing behavior.

Implementation is complete only when every confirmed plan item has been applied and the post-change audit is ready to run.

## Phase 3: Verification

1. Run the post-change audit with the same tool and the same metrics as the baseline.
2. Compare the results item by item: the SEO score, the individual audits that failed before, and the Core Web Vitals where measurable.
3. Validate any added or modified structured data with a validator (for example the Rich Results Test) when available.
4. When the comparison shows the planned improvements, summarize the evidence — baseline versus post-change — and ask the user whether they consider the task complete.
5. When the comparison does not show the expected improvement, preserve the post-change results as evidence: analyze what did not move and why, and return to Phase 1 on the same goal.
6. When the user confirms completion, stop the loop and provide a concise final summary with the baseline, the post-change numbers, and the items applied or skipped.

Ask completion directly, for example: "Do you consider this SEO improvement complete, or should I continue iterating?"

## Reliability Rules

- Treat lab data and field data as different signals: lab measures one controlled run, field measures real users over time; when both exist, report both.
- Keep the scope on the pages and components the evidence points to; widen it only when that evidence shows the problem is elsewhere.
- Ground every recommendation in the supporting references; when a rule is not covered there, research the official Google Search Central documentation before applying it.
- When a command cannot be run, say why and use the next best verification method.

## Portable Harness Notes

Map each phase to the tools the current harness exposes (file, search, terminal, browser, MCP). The required behavior is the loop, not a specific tool name.
