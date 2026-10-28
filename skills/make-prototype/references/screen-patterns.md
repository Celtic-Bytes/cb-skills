# Screen Patterns — Structure, Sample Data, and States

How to organize a multi-screen prototype so it is easy to build, easy to navigate, and easy to change.

## Folder Structure

```text
prototype/
├── README.md           # what this is, how to open it, and the debug mode
├── index.html          # the entry page: either the first screen or a map of all screens
├── screen-name.html    # one page per screen, named after what it shows
├── styles.css          # shared styles: layout, components, theme
├── data.js             # the sample data every screen reads from
├── app.js              # shared behavior when more than one page needs it
└── debug.js            # optional numbered badges for referencing elements
```

Rules:

- One screen per file; a change to a screen touches one file.
- All pages link the same `styles.css` and `data.js`, so the look and the data have one home.
- The entry page (`index.html`) is where the user opens first; when the flow has a natural first screen it is that screen, otherwise it is a simple map with a link to each screen.
- The `README.md` says what the folder is (a throwaway prototype), how to open it, and how the debug mode works; it must survive on its own for anyone who opens the folder later.

## Navigation

- Link screens with real `<a href>` elements in the places the real app would put them: top bars, buttons, list rows, tabs.
- Show the current screen in the navigation (a highlighted or active state) so the user always knows where they are.
- Include the back path: a flow of three screens needs a way to get from the third back to the first, not only forward links.

## Element IDs and Debugging

How the user and the agent point to specific elements while iterating. Without this, "the button on the left card" is ambiguous; with it, "button 1" is exact.

### Semantic IDs (always on, invisible)

- Give every interactive element and every important content region a stable, descriptive ID: `#checkout-button`, `#cart-total`, `#product-list`.
- Keep IDs stable across iterations: do not rename an existing ID because the screen changed; add new ones as the prototype grows.

### Numbered badges (opt-in, via `debug.js`)

- The shared `debug.js` script (about twenty lines) overlays numbered badges on the key elements.
- The numbering comes from a fixed, registered list (for example an `elements` array in `data.js`), never from DOM order: inserting a new element must not shift the numbers of the ones that were already referenced.
- Two ways to turn it on, so the feature is discoverable without knowing the flag: `?debug=1` in the URL, and a small semi-transparent "?" toggle button in a page corner that flips the badges on and off.
- Badge placement: top-left corner of the element, offset outward with a small pointer, like an inspector tool; a badge must never cover the element's own text or content.

### Inventory at Review

- At every review, list the key elements by number: interactive elements (buttons, inputs, links) plus important content regions (lists, totals, cards) — up to about fifteen or twenty; beyond that the inventory stops being useful, and finer details are referred to by description instead.
- When a change renumbers anything, say so explicitly in the next review ("the checkout button is now 3, not 2"), so old references are never silently wrong.

### The Prototype README.md

- Besides what the folder is and how to open it, the `README.md` lists every screen with a link to it, so anyone who opens the folder later — or the agent resuming in a new session — sees in seconds what exists and what is missing.

## Realistic Sample Data

A prototype is judged by how real it feels; fake-looking data makes the reviewer judge the data, not the design.

- Use plausible names, dates, prices, and quantities for the domain: a shop shows real product names and believable prices, not "Item 1 — $10".
- Vary the data: lists need different lengths, some entries longer than others, one or two edge cases (a long title, an empty avatar, a large number) so the layout is tested where it will actually be tested.
- Put all sample data in `data.js` as plain objects or arrays; pages read from it, so changing the data never means editing markup.
- Keep the sample data in the prototype's text language, whatever the user chose.

## States That Matter

For each screen, build the states the flow needs beyond the happy path:

- **Empty**: what the screen says when there is nothing to show ("No projects yet — create your first one"), with the primary action visible.
- **Loading**: a skeleton or spinner version of the screen, so the real app can copy it.
- **Error**: the failure state with a retry action, when the screen depends on something that can fail.

Not every screen needs every state; build the ones the user named or the flow implies, and skip the rest.

## Fidelity Levels

- **Wireframe**: grey boxes, placeholder blocks, no color, no polish. The goal is structure and flow, fast.
- **High fidelity**: real colors, spacing, typography, icons, and images (use simple colored blocks or a free placeholder service for images). The goal is "this is what the app will look like".

When the fidelity is not agreed, default to a clean, neutral high-fidelity look: a system font stack, a single accent color, generous spacing, and no decorative noise.

## Responsive Basics

- For a desktop target: design at a comfortable width (around 1200 px) centered on the page.
- For a mobile target: design at around 390 px wide, centered, with a phone-like frame when it helps.
- For both: make the shared layout flex or grid so the same page degrades sensibly across widths, without writing two sets of pages.
