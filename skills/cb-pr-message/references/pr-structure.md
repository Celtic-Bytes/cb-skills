# PR Structure — Template and Writing Rules

The shape of a message a reviewer can read in thirty seconds. Follow the skeleton, cut everything that does not help the review.

## Title

- One sentence, imperative or noun form: "Add retry to payment callback", "Fix off-by-one in pagination".
- At most about 70 characters; it is the first thing the reviewer sees in the inbox and the feed.
- It states what the PR does, not how: never "Update stuff" or "WIP changes".

## Body Template

```markdown
## What

One to three sentences: what changed and why. The purpose of the branch, not a summary of the diff.

## How

- Bullets grouped by functional area (for example: payments, API, tests), not by file.
- One bullet per meaningful change; several small changes in the same area share one bullet.
- Each bullet states the change and, when non-obvious, the reason in a clause.

## Verified

- The checks that actually ran and their result: "unit tests pass (142)", "manual check of the flow in the dev environment", "CI green on the last push".
- When nothing ran: "Not verified by tests; review the diff carefully." — say it plainly.

## Notes

- Only when something applies: breaking changes, migrations to run, new configuration, dependencies on other PRs, known limitations.
- Omit the whole section when nothing applies; an empty Notes section is noise.
```

## Writing Rules

- Write for the reviewer, not the author: the reviewer does not know the intent behind the branch and does not need the thinking process — they need what changed, why, and what to look at.
- Group by area, never list files: "payments: retry with backoff on 429" beats "edited `payments/client.ts` and `payments/retry.ts`".
- Omit the small: import reordering, a variable rename, formatting, generated output, lockfile bumps — unless one of them changes behavior.
- Link, do not inline: when a detail is long (a migration script, a config diff), name the file or commit and keep the bullet short.
- A Mermaid diagram only when it clarifies a flow or state change that prose cannot say; label the diagram and keep it under about ten lines.
- No secrets: tokens, keys, or personal data that appear in the diff never appear in the message; flag them to the user instead.

## Anti-patterns to Avoid

- The file list disguised as a summary: one bullet per file.
- The thinking log: "first I tried X, then Y failed, so Z" — the reviewer wants Z and why.
- The empty Verified: a check claimed but not run.
- The wall of text: more than a screenful; if it needs scrolling, cut it.
- The decorative diagram: a chart that restates what the bullets already say.

## Example (short, real)

```markdown
## What

The payment callback drops retries when the provider returns 429, so failed
charges are not retried. This adds bounded retry with backoff for that case.

## How

- payments: retry callback processing up to 3 times with exponential backoff on 429 and 5xx.
- config: new `PAYMENT_RETRY_MAX` setting, defaults to 3.
- tests: cover 429, 500, and the give-up path after the last retry.

## Verified

- Unit tests pass (142).
- Manual run against the sandbox provider reproduces the old failure and the fix.

## Notes

- No migration. The new setting is optional; existing deployments keep the old behavior until it is set.
```
