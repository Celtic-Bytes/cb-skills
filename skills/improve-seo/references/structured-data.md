# Structured Data — Types and Validation

Primary sources: https://developers.google.com/search/docs/appearance/structured-data and https://schema.org.

## Format

- Use JSON-LD in a `<script type="application/ld+json">` block in the page head; it is the format Google recommends.
- Use the schema.org vocabulary. Google supports only a subset of schema.org types; the Google Search Central documentation is the authority on which types it reads and which rich results they produce.

## Type Selection by Content

| Content | Types to consider |
| --- | --- |
| Every site | `WebSite`, `Organization` |
| Blog or news | `Article`, `BlogPosting` |
| E-commerce | `Product`, `Offer` |
| FAQ sections | `FAQPage` |
| Deep site structure | `BreadcrumbList` |
| Recipes | `Recipe` |
| Video pages | `VideoObject` |
| Events | `Event` |
| Physical locations | `LocalBusiness` |

## Rules

- Only mark up content that is visible on the page; do not describe content that is not there.
- Fill required properties correctly — a rich result is suppressed when required data is missing.
- Validate with the Rich Results Test before shipping, and check the Enhancements report in Search Console after deployment.
- Adding new structured data is a Safe change; migrating or rewriting existing structured data is Risky, because existing rich results can break.
