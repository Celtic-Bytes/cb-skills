# Core Web Vitals — Targets and Most Effective Fixes

Primary sources: https://web.dev/articles/vitals and https://web.dev/articles/top-cwv.

## Targets

Google measures the 75th percentile of real users over 28 days (field data). The "good" thresholds:

| Metric | What it measures | Good |
| --- | --- | --- |
| LCP | Largest Contentful Paint — load speed | ≤ 2.5 s |
| INP | Interaction to Next Paint — interactivity | ≤ 200 ms |
| CLS | Cumulative Layout Shift — visual stability | ≤ 0.1 |

Lab data (Lighthouse) measures one controlled run and is used to find problems; field data (CrUX) is what Google ranks on. A clean lab run does not guarantee good field numbers.

## INP

1. Yield often to break up long tasks: split work and use `await` or `scheduler.yield()` between chunks so the main thread stays responsive.
2. Avoid unnecessary JavaScript: remove code that does not run on the page, defer code that is not needed at load, and keep third-party scripts minimal.
3. Avoid large rendering updates: update the DOM in small batches rather than one big rewrite after an interaction.

## LCP

1. Make the LCP resource discoverable in the HTML and prioritized: reference it directly in the markup, add `fetchpriority="high"`, and preload it when it is not discoverable (for example a background image).
2. Aim for instant navigations: use prefetch and prerender for the next page so the navigation starts before the user waits.
3. Use a CDN to reduce TTFB: serve assets from an edge close to the user.

## CLS

1. Set explicit sizes on content loaded from the page: `width` and `height` attributes on images, or `aspect-ratio` in CSS; use a sensible `min-height` for dynamic containers (ads, embeds) instead of the default 0.
2. Ensure pages are eligible for the bfcache: test with the DevTools bfcache tester or the Not Restored Reasons API; the bfcache removes layout shifts on back/forward navigation.
3. Animate `transform`, not layout properties: animating `top`, `left`, `margin`, or `border` causes layout shifts; `transform: translateX/Y()` runs on the compositor and does not shift layout.
