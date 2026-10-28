# Google Search Central — Key Rules

Primary source: https://developers.google.com/search/docs. Google's own documentation is the authority on what Google uses; where other sources disagree, this wins.

## Content

- Content must be original, high-quality, and written for users, not for search engines.
- Keep the main content visible in the HTML and reachable with normal navigation.

## Crawlability and Indexability

- Serve the site over HTTPS.
- Keep `robots.txt` correct: it controls which URLs the crawler may fetch.
- Use `meta robots` tags per page to control indexing of individual pages.
- Provide an XML sitemap of the important pages and keep it up to date.
- Prefer server-side rendering so the content is present in the initial HTML response.

## URL and Site Structure

- Use descriptive, stable URLs; avoid unnecessary parameters and volatile tokens.
- Use a logical semantic heading hierarchy: one `h1` per page, then `h2`/`h3` in order.
- Connect related pages with internal links that use descriptive anchor text.

## Meta Tags

- One unique, descriptive `<title>` per page (about 60 characters is the working target).
- One unique `meta description` per page; it becomes the search snippet when present.
- Use a canonical tag when the same content is reachable at multiple URLs.
- Use `hreflang` when the site serves different languages or regions.

## Images

- Give every image a descriptive `alt` attribute; leave it empty for purely decorative images.
- Serve modern formats (WebP, AVIF) where supported, with a fallback.
- Size images for their display context; do not serve a full-resolution file for a thumbnail.

## Links

- Use descriptive anchor text that matches the target page's topic.
- Keep important content and navigation reachable without JavaScript execution.
