# Lighthouse and Audit Tools — Before and After

How to run the baseline and post-change audits with what is already available. Use the first option that exists in the harness, and keep the same option for both audits so the comparison is fair.

## 1. SEO MCP (preferred when installed)

When an SEO MCP server is installed (for example the `chrome-devtools` server exposes a `lighthouse_audit` tool), run the audit through it: it runs in the browser without extra setup.

## 2. Lighthouse CLI

Requires Node 22+. Categories: `accessibility`, `best-practices`, `performance`, `seo`.

```bash
npx lighthouse <url> \
  --output json \
  --only-categories=seo,performance,accessibility,best-practices \
  --chrome-flags="--headless"
```

Useful flags: `--preset=perf` (performance only), `--preset=desktop`, `--view` (opens the report).

## 3. PageSpeed Insights API v5

Combines lab data (Lighthouse) and field data (CrUX, real users over 28 days). Works without an API key at limited rates; add `&key=<key>` for higher limits.

```bash
curl "https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=<url>"
```

Read the `lighthouseResult` (lab) and the `loadingExperience` (field) sections. Note: the CrUX data inside the PSI API is planned for discontinuation; for long-term field tracking, use the CrUX API directly.

## What to Compare Between Baseline and Post-Change

- The SEO category score and the individual audits that failed before.
- LCP, INP, and CLS where a public URL allows field data.
- For local projects without a public URL: the lab scores and the failed audits only, and say so in the summary.
