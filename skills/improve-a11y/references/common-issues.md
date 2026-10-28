# Common Accessibility Issues — Concrete Fixes

The fixes grouped by issue category. Each entry names the WCAG criterion it addresses. Use native semantic HTML before ARIA in every case.

## Text Alternatives (1.1.1)

- Content images: a descriptive `alt` that conveys the same information as the image.
- Decorative images: `alt=""` (empty, not omitted) so assistive technology skips them.
- Icon-only buttons: `aria-label` naming the action ("Close", "Add to cart").
- Groups of related images: describe the group once on a wrapping element, mark the individual images decorative.
- Text rendered as an image: replace it with real text.

## Contrast (1.4.1, 1.4.3, 1.4.11)

- Body text: 4.5:1 against the background; large text (18pt, or 14pt bold): 3:1.
- Controls and meaningful graphics (input borders, icons that convey state): 3:1 against adjacent colors.
- Never rely on color alone for state: pair it with an icon, text, or pattern.
- Fix by adjusting the foreground or background color, not by making text larger; check the fixed color against all the backgrounds it appears on (hover, disabled, dark mode).

## Keyboard and Focus (2.1.1, 2.1.2, 2.4.3, 2.4.7)

- Every interactive element reachable and operable with Tab, Enter/Space, and arrow keys where the pattern expects them.
- Never remove the visible focus indicator; if the design requires a custom one, make it at least as visible (a 2px outline or equivalent).
- Keep the DOM order equal to the visual reading order instead of fixing it with `tabindex`; a `tabindex` greater than 0 breaks the natural flow.
- When new content appears (a dialog, a filter result, an error), move focus to it or its container.
- In modals, trap focus inside while open and return it to the trigger on close.

## Forms (3.3.2, 3.3.3, 1.3.6)

- Associate every input with a `<label>` (via wrapping, `for`/`id`); placeholder text is not a label.
- Report errors next to the field, associate them with it (`aria-describedby`), and suggest the fix.
- Use `aria-live="polite"` regions for asynchronous results so they are announced without stealing focus.
- Add `autocomplete` attributes on fields with a standard purpose (name, email, street, postal code) — WCAG 2.2 criterion 1.3.6.

## Tables (1.3.1)

- Data tables: `<caption>` for the summary, `<th>` with `scope="col"` or `scope="row"` for headers.
- Layout should not be built with tables; use CSS grid/flex instead.

## Structure and Landmarks (1.3.1, 2.4.6)

- One `h1` per page, then a sequential hierarchy without skipped levels.
- Landmarks: `<header>`, `<nav>`, `<main>` (exactly one), `<footer>`; name multiple navs with `aria-label`.
- A skip link ("Skip to main content") as the first focusable element.
- The document language on `<html lang>`, and `lang` on runs of a different language.

## ARIA (4.1.2, 4.1.3)

- First rule: if a native element does the job (`button`, `a`, `input`, `details`, `dialog`, `select`), use it; ARIA on top of native elements is where most breakage comes from.
- When a pattern needs ARIA (tabs, combobox, tree), follow the WAI-ARIA Authoring Practices (https://www.w3.org/WAI/ARIA/apg/) and keep name, role, and value complete — a control with a visible label but no accessible name is the most common ARIA failure.
- Do not apply ARIA roles to elements that cannot be focusable when the role expects focus.

## Motion and Interaction (2.3.3, 2.5.7, 2.5.8)

- Respect `prefers-reduced-motion`: disable or simplify non-essential animation.
- Drag and drop needs a single-pointer alternative (buttons that move an item step by step).
- Touch targets of at least 24x24 CSS pixels, with spacing between adjacent targets.
