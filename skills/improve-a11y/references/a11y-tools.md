# Accessibility Tools — Audits, Manual Checks, and Limits

How to run the baseline and post-change audits with what is already available. Use the first option that exists in the harness, and keep the same option, rules, and scope for both audits so the comparison is fair.

## 1. Accessibility MCP (preferred when installed)

When an accessibility MCP server is installed (for example the `chrome-devtools` server exposes a `lighthouse_audit` tool), run the audit through it: it runs in the browser without extra setup.

## 2. axe-core CLI (deepest automated coverage)

The de facto standard for automated accessibility testing. It runs Chrome in headless mode by default.

```bash
npx @axe-core/cli <url> --tags wcag2aa --stdout
```

Useful flags:

- `--tags wcag2a`, `wcag2aa`, `wcag2aaa`: run all rules of that WCAG level.
- `--rules color-contrast,html-has-lang`: run a specific set of rules.
- `--include "#main" --exclude "#aside"`: scope the audit to a CSS selector — this is how a single component is audited in context.
- `--stdout`: print the full JSON result (pipe it to a file for the baseline).
- `--exit`: exit with code 1 when any rule fails — for CI.
- `--load-delay=2000`: wait after load before auditing, for slow single-page apps.

The JSON result groups issues as `violations` (failed rules with the affected elements and a hint) and `incomplete` (rules axe could not decide automatically — these need manual review). Compare runs by rule ID.

## 3. Lighthouse CLI

Requires Node 22+. The accessibility score is a weighted average of about 55 audits (weights 3, 7, or 10 by user impact, based on axe rules). Each audit is pass or fail: if some buttons lack an accessible name, the whole `button-name` audit fails.

```bash
npx lighthouse <url> \
  --output json \
  --only-categories=accessibility \
  --chrome-flags="--headless"
```

The heaviest audits (weight 10) include `image-alt`, `button-name`, `label`, `select-name`, `meta-viewport`, `meta-refresh`, `td-has-header`, `video-caption`, and the ARIA validity audits (`aria-roles`, `aria-valid-attr`, `aria-required-attr`, `aria-required-children`, `aria-required-parent`, `aria-hidden-body`, `duplicate-id-aria`).

## 4. axe-core in the project's tests

When the project renders components in a test environment, run axe-core in the DOM at the point the component becomes visible:

```js
import axe from "axe-core";

const results = await axe.run(component);
expect(results.violations).toEqual([]);
```

This is the equivalent of TDD for accessibility: the smallest test that proves the component is not currently accessible.

## Manual Checklist (not automated)

Lighthouse lists these as manual checks; they do not affect the score but are the official list of what automation cannot see. Walk them in Phase 1 and note in the final summary which ones the user should verify:

- Custom controls have ARIA roles.
- Custom controls have associated labels.
- The user's focus is not trapped in a component.
- Interactive controls are keyboard-focusable.
- Interactive elements indicate their purpose and state (affordance).
- The page has a logical tab order.
- Focus is directed to new content added to the page.
- Offscreen content is hidden from assistive technology.
- HTML5 landmark elements are used to improve navigation.
- The visual order on the page follows the DOM order.

## Limits of Automation

axe-core finds on average about 57% of WCAG issues automatically and returns zero false positives; whatever it returns as `incomplete`, and everything in the manual checklist, needs a human. A clean automated audit is a floor, not proof of conformance — state this in every summary.
